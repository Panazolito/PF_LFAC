// Conecta la interfaz web de BootSim DSL fuera del hilo principal:
// 1. Si está corriendo 'python codigo/servidor_web.py', usa el servidor local de Python (instantáneo).
// 2. Si se abre desde GitHub Pages (https://panazolito.github.io/PF_LFAC/), carga Pyodide (Python en WebAssembly)
//    y ejecuta exactamente los mismos archivos de codigo/ y PLY 3.11 directamente en el navegador.

const PYODIDE_CDN = 'https://cdn.jsdelivr.net/pyodide/v0.27.5/full/';

let servidorDisponible = false;
let py = null;
let puente = null;
const decir = (mensaje) => postMessage(mensaje);

async function probarServidorLocal() {
  try {
    const r = await fetch(new URL('../api/reglas', import.meta.url), { cache: 'no-store' });
    if (!r.ok) return null;
    const ct = r.headers.get('content-type') || '';
    if (!ct.includes('application/json')) return null;
    return await r.json();
  } catch (e) {
    return null;
  }
}

async function iniciarPyodide() {
  decir({ tipo: 'estado', texto: 'Cargando motor de Python en el navegador (Pyodide)…' });
  const mod = await import(`${PYODIDE_CDN}pyodide.mjs`);
  py = await mod.loadPyodide({ indexURL: PYODIDE_CDN });

  decir({ tipo: 'estado', texto: 'Cargando módulos de BootSim DSL y PLY 3.11…' });
  const base = new URL('../py/', import.meta.url);
  const respMan = await fetch(new URL('manifest.json', base), { cache: 'no-store' });
  if (!respMan.ok) {
    throw new Error("No se encontró el paquete estático ni el servidor local ('python codigo/servidor_web.py')");
  }
  const manifiesto = await respMan.json();
  const archivos = await Promise.all(
    manifiesto.archivos.map(async (nombre) => {
      const r = await fetch(new URL(nombre, base));
      if (!r.ok) throw new Error(`No se pudo cargar ${nombre} (HTTP ${r.status})`);
      return [nombre, new Uint8Array(await r.arrayBuffer())];
    }),
  );
  for (const [nombre, bytes] of archivos) {
    const destino = `/home/pyodide/bootsim/${nombre}`;
    py.FS.mkdirTree(destino.slice(0, destino.lastIndexOf('/')));
    py.FS.writeFile(destino, bytes);
  }

  py.runPython("import sys\nsys.path.insert(0, '/home/pyodide/bootsim')\nimport puente");
  puente = py.pyimport('puente');

  decir({ tipo: 'estado', texto: 'Construyendo tablas LALR(1) con PLY 3.11…' });
  puente.analizar_texto_json('POWER_ON;\n', 'calentar.dsl', false);

  const reglas = JSON.parse(puente.reglas_json());
  reglas.modo = 'navegador';
  decir({ tipo: 'listo', reglas });
}

async function iniciar() {
  try {
    decir({ tipo: 'estado', texto: 'Conectando con el motor de Python (PLY 3.11)…' });

    const reglasLocales = await probarServidorLocal();
    if (reglasLocales) {
      servidorDisponible = true;
      reglasLocales.modo = 'local';
      decir({ tipo: 'listo', reglas: reglasLocales });
      return;
    }

    await iniciarPyodide();
  } catch (error) {
    decir({
      tipo: 'fallo',
      mensaje: String((error && error.message) || error),
    });
  }
}

onmessage = async (evento) => {
  const { id, tipo, texto, ruta, debug } = evento.data;
  if (tipo !== 'ejecutar') return;

  if (servidorDisponible) {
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
    return;
  }

  if (!puente) return;
  try {
    const inicio = performance.now();
    const datos = JSON.parse(puente.analizar_texto_json(texto, ruta || 'programa.dsl', !!debug));
    datos.milisegundos = Math.round(performance.now() - inicio);
    decir({ id, tipo: 'resultado', datos });
  } catch (error) {
    decir({ id, tipo: 'error', mensaje: String((error && error.message) || error) });
  }
};

iniciar();
