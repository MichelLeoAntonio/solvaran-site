import { build } from 'esbuild';
import fs from 'fs';
const out = process.argv[2];
const r = await build({ entryPoints:['verify.jsx'], bundle:true, minify:true, format:'iife', write:false, jsx:'automatic', define:{'process.env.NODE_ENV':'"production"'}, target:'es2020', legalComments:'none' });
const js = r.outputFiles[0].text.replace(/<\/script/gi,'<\\/script');
const css = fs.readFileSync('sv.css','utf8') + fs.readFileSync('extra.css','utf8');
const d = 'Check a Solvaran achievement badge, card or certificate against the public registry. No account, no payment.';
const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Verification Center · Solvaran</title><meta name="description" content="${d}"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><meta name="theme-color" content="#0B0B0D"><meta property="og:type" content="website"><meta property="og:site_name" content="Solvaran"><meta property="og:title" content="Verification Center · Solvaran"><meta property="og:description" content="${d}"><meta property="og:url" content="https://solvaran.com/verify/"><meta name="twitter:card" content="summary">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<style>${css}</style></head><body><div id="root"></div><noscript><p style="padding:40px;font:16px system-ui;color:#B4B4AC">The Verification Center needs JavaScript. The public registry is not live yet.</p></noscript><script>${js}</script></body></html>`;
fs.mkdirSync(out,{recursive:true});
fs.writeFileSync(out+'/index.html', html);
console.log('bytes', html.length);
