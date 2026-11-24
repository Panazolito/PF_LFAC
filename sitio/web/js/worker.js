// Corre el motor de Python de BootSim DSL fuera del hilo principal:
// 1. Si se abre con 'python codigo/servidor_web.py', se conecta al instante con el Python local (0 MB de descarga, sin requerir npm ni internet).
// 2. Si se publica estáticamente en GitHub Pages, usa Pyodide (WebAssembly).

let py = null;
let puente = null;
let usarServidorLocal = false;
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
    decir({ tipo: 'estado', texto: 'Conectando con el motor de Python (PLY 3.11)…' });

    const reglasLocales = await probarServidorLocal();
    if (reglasLocales) {
      usarServidorLocal = true;
      decir({ tipo: 'listo', reglas: reglasLocales });
      return;
    }

    decir({ tipo: 'estado', texto: 'Descargando el motor de Python (Pyodide)…' });
    const modPyodide = await import('../pyodide/pyodide.mjs');
    py = await modPyodide.loadPyodide({ indexURL: new URL('../pyodide/', import.meta.url).href });

    decir({ tipo: 'estado', texto: 'Cargando el código de BootSim…' });
    const base = new URL('../py/', import.meta.url);
    const manifiesto = await (await fetch(new URL('manifest.json', base))).json();
    const archivos = await Promise.all(manifiesto.archivos.map(async (nombre) => {
      const r = await fetch(new URL(nombre, base));
      if (!r.ok) throw new Error(`no se pudo bajar ${nombre} (HTTP ${r.status})`);
      return [nombre, new Uint8Array(await r.arrayBuffer())];
    }));
    for (const [nombre, bytes] of archivos) {
      const destino = `/home/pyodide/bootsim/${nombre}`;
      py.FS.mkdirTree(destino.slice(0, destino.lastIndexOf('/')));
      py.FS.writeFile(destino, bytes);
    }
    py.runPython("import sys\nsys.path.insert(0, '/home/pyodide/bootsim')\nimport puente");
    puente = py.pyimport('puente');

    decir({ tipo: 'estado', texto: 'Generando las tablas del parser con PLY…' });
    py.FS.writeFile('calentar.dsl', 'POWER_ON;\n');
    puente.ejecutar_cli_json('calentar.dsl', false);

    decir({ tipo: 'listo', reglas: JSON.parse(puente.reglas_json()) });
  } catch (error) {
    decir({ tipo: 'fallo', mensaje: String((error && error.message) || error) });
  }
}

onmessage = async (evento) => {
  const { id, tipo, texto, ruta, debug } = evento.data;
  if (tipo !== 'ejecutar') return;

  if (usarServidorLocal) {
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
    const destino = ruta || 'programa.dsl';
    const carpeta = destino.includes('/') ? destino.slice(0, destino.lastIndexOf('/')) : '';
    if (carpeta) py.FS.mkdirTree(carpeta);
    py.FS.writeFile(destino, new TextEncoder().encode(texto));
    const inicio = performance.now();
    const datos = JSON.parse(puente.analizar_json(destino, !!debug));
    datos.milisegundos = Math.round(performance.now() - inicio);
    decir({ id, tipo: 'resultado', datos });
  } catch (error) {
    decir({ id, tipo: 'error', mensaje: String((error && error.message) || error) });
  }
};

iniciar();
