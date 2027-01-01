# site

Página do portfólio, em HTML, CSS e JS puros, sem framework e sem dependência. Abre em inglês e tem botão para português (o navegador em português já abre em pt-BR).

## Rodando local

```bash
sh site/build.sh
npx http-server public
```

O `build.sh` monta a pasta `public/` com o site e os relatórios de API, E2E e carga, que ficam em `/reports`. O relatório mobile não vai para o site porque tem o link da sessão do BrowserStack.

## Deploy

A Vercel lê o `vercel.json` da raiz: roda o `build.sh` e publica a `public/`. Cada push na `main` atualiza o site, e cada PR ganha um link de preview.
