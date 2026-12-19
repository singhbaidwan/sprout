async function startPython() {
  importScripts('./runtime/pyodide.js');
  const indexURL = new URL('./runtime/', self.location.href).href;
  const [python, archive] = await Promise.all([
    self.loadPyodide({ indexURL }),
    fetch('./sprout-python.zip').then(response => {
      if (!response.ok) throw new Error('The Sprout Python files could not be loaded.');
      return response.arrayBuffer();
    }),
  ]);
  python.FS.mkdir('/sprout');
  python.unpackArchive(archive, 'zip', { extractDir: '/sprout' });
  // Player text is passed as data to the bounded interpreter in farm.api.
  python.runPython("import sys\nsys.path.insert(0, '/sprout')\nfrom farm.api import browser_request");
  return python.globals.get('browser_request');
}

const runtime = startPython().catch(error => {
  self.postMessage({ fatal: error.message || 'Browser Python failed to load.' });
  return null;
});

self.addEventListener('message', async ({ data: { id, path, body } }) => {
  const request = await runtime;
  if (request === null) return;
  try {
    self.postMessage({ id, result: JSON.parse(request(path, body)) });
  } catch {
    self.postMessage({ id, error: 'The Python runtime could not process that request.' });
  }
});
