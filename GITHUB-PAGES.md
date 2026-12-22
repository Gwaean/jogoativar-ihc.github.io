# Publicar o ATIVar no GitHub Pages

1. Envie o código deste projeto para um repositório GitHub, na branch `main`.
2. No repositório, abra **Settings → Pages → Build and deployment → GitHub Actions**.
3. Em **Actions**, execute **Publicar no GitHub Pages**, ou envie uma alteração para `main`.
4. O endereço publicado aparece ao final da execução.

O processo gera HTML, CSS, JavaScript e arquivos públicos na pasta `out`. Não precisa de servidor ou conta dos professores. Os PDFs são acessados diretamente, sem ZIP.

O caminho `/nome-do-repositorio` é configurado automaticamente. Para um domínio próprio, configure `PAGES_BASE_PATH: ""` no ambiente da etapa de build e o domínio nas configurações do Pages.

Para gerar localmente: `npm ci` e `npm run build:pages`. Para testar um subdiretório: `PAGES_BASE_PATH=/ativar npm run build:pages`.

Não envie `node_modules`, `.next`, `out`, credenciais ou arquivos `.env`. A pasta `public` contém as imagens e PDFs necessários. A configuração `.openai` e os arquivos de Worker atendem à publicação atual no Sites; o build do GitHub Pages não depende desse serviço.
