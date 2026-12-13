// Lado da apresentação no modo apresentador. Carregado pelo index.html, depois do script principal.
//
// Dois papéis, pela URL:
//   sala       (padrão) a janela que vai para o projetor. P abre o apresentador.html; os comandos dele
//              chegam aqui e a apresentação avisa cada mudança de estado de volta.
//   miniatura  (?modo=miniatura) a apresentação dentro do apresentador. Não toca vídeo por conta própria:
//              a do slide atual segue o vídeo da sala, sem som, pelas mensagens "video"; a do próximo fica
//              parada. Cliques e teclas de verdade vão para o apresentador em vez de agir aqui.
//
// As janelas conversam por postMessage (no file:// uma janela não pode mexer na outra). Toda mensagem
// é {tipo, ...}; cliques viajam em coordenadas do slide (1600 × 900).
(() => {
  const MINIATURA = new URLSearchParams(location.search).get("modo") === "miniatura";

  // coordenadas do slide ⇄ coordenadas da janela, pelo retângulo do slide ativo (que é escalado)
  const retangulo = () => document.querySelector(".slide.ativo").getBoundingClientRect();
  function paraSlide(e){
    const r = retangulo();
    return {x: (e.clientX - r.left) / r.width * 1600, y: (e.clientY - r.top) / r.height * 900};
  }
  function repetirClique(x, y){                       // isTrusted = false: os filtros abaixo deixam passar
    const r = retangulo(), cx = r.left + x / 1600 * r.width, cy = r.top + y / 900 * r.height;
    const alvo = document.elementFromPoint(cx, cy);
    if (alvo) alvo.dispatchEvent(new MouseEvent("click", {bubbles: true, cancelable: true, view: window, clientX: cx, clientY: cy}));
  }

  if (MINIATURA) {
    const enviar = msg => parent.postMessage(msg, "*");
    let quieto = false;                                 // durante "aplicar e avançar", um aviso só, no fim

    const tocar = HTMLMediaElement.prototype.play;     // guardado: só o vídeo que segue a sala o usa
    HTMLMediaElement.prototype.play = function(){ return Promise.resolve(); };
    document.querySelectorAll("video").forEach(v => v.pause());
    const ajuda = document.getElementById("ajuda");
    if (ajuda) ajuda.style.display = "none";

    addEventListener("click", e => {
      if (!e.isTrusted) return;
      e.stopPropagation(); e.preventDefault();
      enviar({tipo: "clique", ...paraSlide(e)});
    }, true);
    addEventListener("keydown", e => {
      if (!e.isTrusted) return;
      e.stopPropagation(); e.preventDefault();
      enviar({tipo: "tecla", key: e.key});
    }, true);
    document.addEventListener("estado", e => { if (!quieto) enviar({tipo: "estado", estado: e.detail}); });
    addEventListener("message", e => {
      const m = e.data;
      if (e.source !== parent || !m || !m.tipo) return;
      if (m.tipo === "aplicar") {
        quieto = true;
        ARIA.aplicar(m.estado);
        if (m.avancar) ARIA.avancar();
        quieto = false;
        enviar({tipo: "estado", estado: ARIA.estado(), resposta: true});
      } else if (m.tipo === "clique") repetirClique(m.x, m.y);
      else if (m.tipo === "video") {                    // acompanha o vídeo da sala: corrige se fugir mais de 0,5 s
        const s = document.querySelector(".slide.ativo"), v = s && s.id === m.id && s.querySelector("video");
        if (!v) return;
        v.muted = true;
        if (Math.abs(v.currentTime - m.t) > 0.5) v.currentTime = m.t;
        if (m.pausado) { if (!v.paused) v.pause(); }
        else if (v.paused) tocar.call(v).catch(() => {});
      }
    });

    // índice para a lista do apresentador; anexo leva o nome que tem nas listas de anexos (.indice)
    const titulo = s => {
      const link = s.classList.contains("anexo") &&
        (document.querySelector(`.indice a[href="#${s.id}"]`) || document.querySelector(`a[href="#${s.id}"]:not(.voltar)`));
      const no = link ? link.firstChild : s.querySelector("h2, h1, .pergunta");
      return (no ? no.textContent : s.id).replace(/\s+/g, " ").trim();
    };
    enviar({tipo: "indice", slides: [...document.querySelectorAll(".slide")].map(s =>
      ({id: s.id, titulo: titulo(s), anexo: s.classList.contains("anexo")}))});
    enviar({tipo: "estado", estado: ARIA.estado()});
    return;
  }

  // ---------------------------------------------------------------- sala
  let painel = null;                                    // a janela do apresentador, quando existe
  const enviar = msg => { if (painel && !painel.closed) painel.postMessage(msg, "*"); };

  // Com duas telas e a permissão "gerenciar janelas" do Chrome (pedida no primeiro P), um P só põe a
  // apresentação em tela cheia no projetor e abre o apresentador na tela do notebook. Sem a permissão,
  // ou com uma tela só, abre como antes: o apresentador na mesma tela, e a apresentação vai para o
  // projetor arrastada, com F. O projetor é a tela que não é a do notebook (isInternal); num PC sem
  // tela interna, a que não tem esta janela.
  async function telas(){
    try {
      if (!("getScreenDetails" in window)) return null;
      const st = await navigator.permissions.query({name: "window-management"});
      if (st.state === "prompt") { getScreenDetails().catch(() => {}); return null; }   // vale do próximo P em diante
      if (st.state !== "granted") return null;
      const d = await getScreenDetails();
      if (d.screens.length < 2) return null;
      const internas = d.screens.filter(s => s.isInternal);
      const projetor = internas.length === 1 ? d.screens.find(s => !s.isInternal) : d.screens.find(s => s !== d.currentScreen);
      const mesa = internas.length === 1 ? internas[0] : d.currentScreen;
      return projetor && mesa && projetor !== mesa ? {projetor, mesa} : null;
    } catch (e) { return null; }
  }
  async function abrirPainel(){
    const t = await telas();
    if (t && document.fullscreenElement === null)
      document.documentElement.requestFullscreen({screen: t.projetor}).catch(() => {});
    if (painel && !painel.closed) { painel.focus(); return; }
    const s = t ? t.mesa : null;
    const onde = s ? `left=${s.availLeft},top=${s.availTop},width=${s.availWidth},height=${s.availHeight}`
                   : `width=${screen.availWidth},height=${screen.availHeight}`;
    painel = window.open("apresentador.html#" + ARIA.estado().id, "aria-apresentador", "popup," + onde);
  }
  addEventListener("keydown", e => {
    if ((e.key === "p" || e.key === "P") && !e.ctrlKey && !e.altKey && !e.metaKey) abrirPainel();
  });
  addEventListener("click", e => { if (e.isTrusted) enviar({tipo: "clique", ...paraSlide(e)}); }, true);
  document.addEventListener("estado", e => enviar({tipo: "estado", estado: e.detail}));
  // vídeo do slide atual: tempo e pausa para a miniatura do apresentador, quatro vezes por segundo
  setInterval(() => {
    if (!painel || painel.closed) return;
    const s = document.querySelector(".slide.ativo"), v = s && s.querySelector("video");
    if (v) enviar({tipo: "video", id: s.id, t: v.currentTime, pausado: v.paused});
  }, 250);
  addEventListener("message", e => {
    const m = e.data;
    if (!m || !m.tipo || e.source === window) return;
    painel = e.source;                                  // reencontra o apresentador depois de um F5 de qualquer lado
    if (m.tipo === "ola") enviar({tipo: "estado", estado: ARIA.estado()});
    else if (m.tipo === "clique") repetirClique(m.x, m.y);
    else if (m.tipo === "cmd") {
      if (m.cmd === "avancar") ARIA.avancar();
      else if (m.cmd === "recuar") ARIA.recuar();
      else if (m.cmd === "tema") ARIA.trocarTema();
      else if (m.cmd === "video") ARIA.video(m.acao);
      else if (m.cmd === "ir") ARIA.irPara(m.id);
    }
  });
})();
