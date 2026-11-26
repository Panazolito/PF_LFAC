// Conecta la interfaz web con el servidor local de BootSim DSL (python codigo/servidor_web.py)
// fuera del hilo principal para mantener fluida la edición y visualización.

let servidorDisponible = false;
const decir = (mensaje) => postMessage(mensaje);

async function probarServidorLocal() {
  try {
    const r = await fetch(new URL('../api/reglas', import.meta.url), { cache: 'no-store' });
    if (!r.ok) return null;
    return await r.json();
  } catch (e) {
    return null;
  }
}

async function iniciar() {
  try {
    decir({ tipo: 'estado', texto: 'Conectando con el motor de Python local (PLY 3.11)…' });

    const reglasLocales = await probarServidorLocal();
    if (!reglasLocales) {
      decir({
        tipo: 'fallo',
        mensaje: "No se detectó el servidor local. Inícialo con 'python codigo/servidor_web.py' y abre http://127.0.0.1:8000/",
      });
      return;
    }

    servidorDisponible = true;
    decir({ tipo: 'listo', reglas: reglasLocales });
  } catch (error) {
    decir({ tipo: 'fallo', mensaje: String((error && error.message) || error) });
  }
}

onmessage = async (evento) => {
  const { id, tipo, texto, ruta, debug } = evento.data;
  if (tipo !== 'ejecutar' || !servidorDisponible) return;

  try {
    const inicio = performance.now();
    const r = await fetch(new URL('../api/analizar', import.meta.url), {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ texto, ruta: ruta || 'programa.dsl', debug: !!debug }),
    });
    if (!r.ok) throw new Error(`HTTP ${r.status}`);
    const datos = await r.json();
    datos.milisegundos = Math.round(performance.now() - inicio);
    decir({ id, tipo: 'resultado', datos });
  } catch (error) {
    decir({ id, tipo: 'error', mensaje: String((error && error.message) || error) });
  }
};

iniciar();
