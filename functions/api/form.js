// Formularios del sitio: se guardan en la base de datos D1 (binding DB).
import { json, origenPermitido, limitado, excedeLimite, turnstileOk, ipHash, guardar } from "../../cf/lib.js";
import { notificar } from "../../cf/notificar.js";

const CAMPOS = {
  contacto: ["motivo", "nombre", "contacto", "mensaje", "autorizo"],
  boletin: ["nombre", "correo"],
  // Postulación de voluntariado: datos para filtrar a las personas antes de la entrevista.
  voluntariado: ["nombre", "edad", "mayor18", "celular", "correo", "distrito", "ocupacion", "conocio", "areas", "disponibilidad", "horas", "ninez", "experiencia", "motivacion", "habilidades", "perfil", "referencia", "antecedentes", "autorizo"],
  reclamaciones: ["nombre", "documento", "telefono", "domicilio", "correo", "tipo", "descripcion", "pedido", "autorizo"],
};

export async function onRequestPost({ request, env, waitUntil }) {
  if (!origenPermitido(request, env)) return json(403, { error: "Origen no permitido" });
  if (limitado(request, "form", 5)) return json(429, { error: "Demasiados envíos seguidos. Espera un minuto." });
  if (await excedeLimite(env, "form-ip", await ipHash(request, env), 6, 600)) return json(429, { error: "Demasiados envíos seguidos. Espera unos minutos." });
  if (await excedeLimite(env, "form-global", "*", 200, 3600)) return json(429, { error: "Estamos recibiendo muchos mensajes. Escríbenos a contacto@ateneapiuraperu.org." });
  const fd = await request.formData().catch(() => null);
  if (!fd) return json(400, { error: "Solicitud inválida" });
  const f = fd.get("form-name");
  if (!CAMPOS[f]) return json(400, { error: "Formulario desconocido" });
  if (fd.get("bot-field")) return json(200, { ok: true });          // trampa antispam
  if (!(await turnstileOk(env, fd.get("cf-turnstile-response"), request))) return json(403, { error: "No pudimos verificar que eres una persona. Recarga la página e inténtalo otra vez." });
  const datos = {};
  for (const k of CAMPOS[f]) datos[k] = fd.getAll(k).map(v => String(v).trim()).filter(Boolean).join(", ").slice(0, 4000);   // getAll: casillas múltiples (áreas, disponibilidad)
  if (CAMPOS[f].includes("autorizo") && !datos.autorizo) return json(400, { error: "Debes autorizar el uso de tus datos." });
  if (f === "voluntariado") {
    if (!datos.mayor18) return json(400, { error: "El voluntariado en la fundación es para personas de 18 años o más." });
    if (!datos.nombre || !datos.celular || !datos.motivacion) return json(400, { error: "Completa tu nombre, tu celular y por qué quieres ser voluntaria o voluntario." });
  }
  let id;
  try {
    id = await guardar(env, f, datos, request);
    if (!id) return json(500, { error: "No pudimos registrar tu mensaje. Escríbenos por WhatsApp." });
  } catch (e) { console.error("D1", e); return json(500, { error: "No pudimos registrar tu mensaje. Escríbenos por WhatsApp." }); }
  // Hoja de reclamación: el código sale del número del mensaje (LR-2026-00012).
  const codigo = f === "reclamaciones" ? `LR-${new Date().getFullYear()}-${String(id).padStart(5, "0")}` : undefined;
  // El correo se envía después de responder, para que la persona no espere.
  // Para que el sitio no sirva de relé de correo hacia terceros: máximo 2 acuses por hora a una misma dirección.
  const destinatario = String(datos.correo || datos.contacto || "").trim().toLowerCase();
  const sinAcuse = /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(destinatario) && await excedeLimite(env, "acuse", destinatario, 2, 3600);
  const aviso = notificar(env, f, datos, id, codigo, { sinAcuse }).catch(e => console.error("notificar", e));
  if (waitUntil) waitUntil(aviso); else await aviso;
  return json(200, { ok: true, codigo });
}
