CONSULTÓRIO DIGITAL - Dr. Genézio Albuquerque
============================================
Estrutura (mantenha exatamente assim, tudo na mesma pasta do repositório):
  index.html, logo.png, logo-branca.png, marmore.jpg, marca-dagua.png, foto.png (foto do orçamento)
  lib/   (bibliotecas jsPDF e pdf-lib, para o app não depender de site externo)
  docs/  (pasta com os PDFs da aba "Outros documentos", usados também no preenchimento automático)

COMO PUBLICAR NO GITHUB PAGES
1. Em github.com, clique em "New repository", dê um nome (ex.: consultorio) e crie.
2. Descompacte o zip no computador. Em "Add file > Upload files", arraste os 5 arquivos
   e a PASTA docs inteira (arrastar a pasta mantém a estrutura) e clique em "Commit changes".
3. Vá em Settings > Pages. Em "Branch", escolha "main" e a pasta "/ (root)". Salve.
4. Em 1 a 2 minutos o endereço aparece em Settings > Pages.
5. No tablet, abra o endereço e, em Configurações, envie seu carimbo e sua rubrica.

PARA ATUALIZAR UMA VERSÃO JÁ PUBLICADA
Envie de novo o index.html, a pasta lib e a pasta docs (substituindo os arquivos). Os dados dos pacientes ficam
no navegador do aparelho e não são apagados pela atualização do código. Exporte um backup antes.

PREENCHIMENTO AUTOMÁTICO (aba "Outros documentos")
Termo de consentimento, contrato, orientações pós-operatórias e encaminhamento completo saem do PDF
original já com os dados do paciente. Assinaturas e rubricas ficam em branco.
O prontuário é preenchido à mão no tablet (não é automático, de propósito).

IMPORTANTE
- O endereço do GitHub Pages é público, e os PDFs da pasta docs também ficam acessíveis a quem
  tiver o link. São modelos em branco, sem dados de pacientes.
- Pacientes, histórico, modelos de prescrição, carimbo e rubrica ficam SOMENTE no navegador do aparelho.
  Não coloque carimbo nem rubrica dentro do repositório.
- Limpar os dados do navegador apaga tudo: use Configurações > Exportar backup com frequência.
- Cada aparelho tem seus próprios dados (não há sincronização).
- O ditado por voz funciona no Chrome e no Edge. Teste cada documento antes de usar com pacientes.
