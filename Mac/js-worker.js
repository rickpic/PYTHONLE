// PYTHONLE — Javale: il JavaScript gira in un Web Worker, così un ciclo infinito non blocca il sito (app.js lo termina).
importScripts("js-motore.js");
addEventListener("unhandledrejection", e => { e.preventDefault(); if (self.__pylRifiuto) self.__pylRifiuto(e.reason); });
const posta = self.postMessage.bind(self);
self.onmessage = async e => {
  const { src, opz } = e.data;
  const r = await pylEsegui(src, { ...opz, emetti: opz.diretta ? t => posta({ t }) : null });
  posta({ r });
};
