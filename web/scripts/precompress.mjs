import { readdir, readFile, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
import { gzipSync } from 'node:zlib';

async function compressDirectory(directory) {
  for (const entry of await readdir(directory, { withFileTypes: true })) {
    const path = join(directory, entry.name);
    if (entry.isDirectory()) await compressDirectory(path);
    else if (/\.(glb|js|css|html|svg)$/.test(entry.name)) {
      const original = await readFile(path);
      const compressed = gzipSync(original, { level: 9 });
      if (compressed.length < original.length) {
        await writeFile(`${path}.gz`, compressed);
        console.log(`${entry.name}  ${(original.length / 1048576).toFixed(2)} MB → ${(compressed.length / 1048576).toFixed(2)} MB gzip`);
      }
    }
  }
}
await compressDirectory('dist');
