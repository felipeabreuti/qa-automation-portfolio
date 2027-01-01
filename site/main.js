const ptBR = {
  'nav.projects': 'Projetos',
  'nav.stack': 'Stack',
  'nav.contact': 'Contato',
  'hero.eyebrow': 'QA Sênior',
  'hero.title': 'Automação de testes que roda a cada push.',
  'hero.lead': 'Crio e mantenho suítes automatizadas de API, web, mobile e carga, com relatórios que dá para abrir e pipelines de CI que pegam regressão cedo.',
  'hero.cta': 'Ver os projetos',
  'projects.title': 'Projetos',
  'projects.api': '13 testes de login, usuários e produtos. Toda criação, alteração e exclusão é conferida com um GET depois, e o corpo da resposta é comparado inteiro, então um campo a mais também quebra o teste.',
  'projects.e2e': '8 testes de login e checkout, em paralelo. Um usuário lento prova que a suíte depende do auto-wait do Playwright, e não de sleep. Screenshot em todo teste e trace nas falhas.',
  'projects.app': 'Login e checkout num Pixel 8 real na nuvem. Cada etapa vai para a timeline da sessão e o resultado é enviado de volta para o BrowserStack.',
  'projects.loadTag': 'Carga',
  'projects.load': '100 usuários virtuais por 5 minutos: 12.460 requisições, 0% de erro, p95 de 256,9 ms. Os thresholds foram ajustados para perto da latência medida, por endpoint.',
  'projects.ci': 'Todas as suítes rodam no GitHub Actions. O job mobile roda em PR e sob demanda, porque consome minutos do BrowserStack.',
  'links.report': 'Relatório',
  'links.code': 'Código',
  'stack.title': 'Stack',
  'contact.title': 'Contato',
  'contact.text': 'Disponível para freelas e projetos remotos de automação de testes.',
};

const elements = document.querySelectorAll('[data-i18n]');
const en = {};
elements.forEach((el) => { en[el.dataset.i18n] = el.textContent; });

const toggle = document.getElementById('lang-toggle');

function setLang(lang) {
  const dict = lang === 'pt-BR' ? ptBR : en;
  elements.forEach((el) => {
    const text = dict[el.dataset.i18n];
    if (text) el.textContent = text;
  });
  document.documentElement.lang = lang;
  toggle.textContent = lang === 'pt-BR' ? 'EN' : 'PT';
  toggle.setAttribute('aria-label', lang === 'pt-BR' ? 'Switch language to English' : 'Mudar idioma para português');
  localStorage.setItem('lang', lang);
}

toggle.addEventListener('click', () => {
  setLang(document.documentElement.lang === 'pt-BR' ? 'en' : 'pt-BR');
});

const saved = localStorage.getItem('lang');
const browserPt = navigator.language && navigator.language.toLowerCase().startsWith('pt');
setLang(saved || (browserPt ? 'pt-BR' : 'en'));

document.getElementById('year').textContent = new Date().getFullYear();
