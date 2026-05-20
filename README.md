# Avaliação de Trabalhos — Summit 2026

Plataforma para avaliação dos 57 trabalhos do Summit 2026 pelos 13 avaliadores em 4 critérios.

## Funcionalidades

- **Cores de status no card** — cinza (não avaliado), amarelo (parcial), verde (completo)
- **Filtros** — todos, não avaliados, parciais, completos
- **Busca** por título, autor ou tema
- **Barra de progresso pessoal** atualizada em tempo real
- **Botão "Próximo não avaliado"** para acelerar o fluxo
- **Histórico** de quem já avaliou cada trabalho (visível em cada card)
- **Exportar/Importar JSON** para backup e consolidação

## Onde hospedar — 3 opções

### Opção 1: GitHub Pages + LocalStorage (mais simples)

**Quando usar:** projeto piloto, poucos avaliadores, ou se topa consolidar JSONs manualmente.

**Limitação:** cada avaliador só vê o que ele mesmo avaliou. Precisa exportar JSON ao final.

**Passos:**
1. Crie conta em [github.com](https://github.com)
2. Crie um repositório público chamado `avaliacao-summit-2026`
3. Faça upload de `index.html` e `README.md`
4. Vá em **Settings → Pages → Source: main branch → Save**
5. Em 1-2 minutos a URL ficará disponível: `https://SEU_USUARIO.github.io/avaliacao-summit-2026/`
6. Compartilhe a URL com os 13 avaliadores

### Opção 2: GitHub Pages + Firebase Firestore (recomendada)

**Quando usar:** quer todos vendo os dados em tempo real, sem precisar coletar JSONs.

**Vantagens:**
- Avaliações de todos consolidadas automaticamente
- Cada avaliador vê o que os outros já avaliaram
- Gratuito (limite de 50.000 leituras/dia — você usaria ~3.000 no projeto inteiro)
- A página continua no GitHub Pages

**Passos:**
1. Faça os passos 1-5 da Opção 1
2. Acesse [console.firebase.google.com](https://console.firebase.google.com) (precisa de conta Google)
3. Clique em **Adicionar projeto** → nomeie `summit-2026-avaliacoes`
4. No painel do projeto: **Build → Firestore Database → Criar banco**
5. Escolha modo **teste** (válido por 30 dias, suficiente para o projeto)
6. Vá em **Configurações do projeto → Seus aplicativos → Web (</>) → Registrar**
7. Copie o objeto `firebaseConfig` que aparece
8. Me peça para adaptar o `index.html` colando essa configuração — eu troco LocalStorage por Firebase

### Opção 3: Vercel ou Netlify (para desenvolvedores)

Permite criar backend próprio com Serverless Functions. Mais flexível, mais complexo. Não recomendo para este projeto — Firebase resolve tudo o que você precisa.

## Como os avaliadores usam (versão atual)

1. Acessam a URL
2. Selecionam o nome no menu **Avaliador** no topo (filtra os cards e aparece o progresso)
3. Para cada trabalho:
   - Selecionam o avaliador (já vem preenchido)
   - Escolhem um dos 4 critérios
   - Atribuem uma nota de 1 a 5
   - Clicam em **Salvar**
4. O card muda de cor (amarelo = parcial, verde = completo)
5. Ao terminar todos os trabalhos, clicam em **⬇ Exportar** e enviam o JSON ao organizador

## Avisos importantes (versão LocalStorage)

⚠️ Os dados ficam **apenas no navegador de cada avaliador**:
- Use sempre o **mesmo navegador e mesmo computador**
- **Não limpe cache/cookies** até terminar
- Exporte o JSON regularmente como backup
