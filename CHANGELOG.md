# Changelog

Formato: [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/), versões em [SemVer](https://semver.org/lang/pt-BR/).

## [Próximas]

### Planejado para a 1.2.0
- **Menu do Deckport dentro do menu do jogo** (pedido do Kewin, 2026-12-02; Wonder já é assim e o SMW vai ser). As abas
  de hoje (Gráficos, Controle, Extras, Conquistas, Sobre) viram entradas do menu Opções e do menu de Pausa do próprio
  jogo, no visual dele. "Aplicar e reiniciar" e o idioma continuam.
  - Primeiro passo é investigar: achar no executável onde o jogo monta a lista do menu Opções/Pausa e como ele desenha
    cada item. Caminho preferido: uma entrada "Deckport" nessa lista, e as páginas abrem com o mesmo desenho das telas
    de opções do jogo (o menu atual já imita esse visual). Se o menu do jogo não aceitar entrada nova sem reescrever
    a interface dele, o plano B é o port desenhar a entrada por cima da lista, no lugar exato de um item.
  - Botão View: o jogo original usa o touchpad, não o View. O View fica como atalho que abre direto as páginas do
    Deckport (útil no meio de uma cena); decidir com o Kewin se ele prefere o View livre.
  - Quando entrar: reescrever a regra 8 do `CLAUDE.md` (menu do View), o README e as imagens do menu, e conferir no
    Deck por print nos dois menus (Opções e Pausa).

## [1.1.0] - 2026-12-02

### Adicionado
- **Aba Conquistas** no menu do botão View: os 48 troféus do próprio jogo, lidos dos seus saves, com os
  desbloqueados primeiro (e a data) e os que faltam depois. A data é a de quando o port registrou o troféu: os
  conquistados antes desta versão aparecem com a data da primeira abertura nela.
- Aviso de conquista no padrão dos ports Deckport: um cartão no canto de baixo à direita, com medalha, "Conquista
  desbloqueada" e o nome do troféu, por 6 segundos.

### Mudado
- **Logo, capa e artes originais do jogo** em todo lugar (instalador, tela de atualização, tela de abertura do port,
  biblioteca da Steam, README). Acabaram o selo STEAMDECK VERSION e as artes com o Steam Deck. O repositório é
  público e não guarda arte de terceiros: o instalador baixa as originais do SteamGridDB na hora (sem internet, usa as
  do próprio dump), e a tela de abertura usa o fundo de PS4 do jogo instalado. Quem já tem o port ganha as artes novas
  no atalho da Steam na primeira abertura (a Steam mostra depois de reiniciar). Os vídeos tutoriais foram refeitos
  com as artes originais.
- Port atualizado com o iss_pc de HayatoG até 30/11 (merge do `developer`, fadf934): correção da "cidade preta"
  (o jogo não espera mais pacotes de instalação do PS4), pausa a 60 FPS, tabela de iluminação pela memória de vídeo,
  correção do upscaler temporal em placas AMD, troféus com aviso e registro, a versão europeia reconhecida pelo
  próprio port (pelo executável), tempo de GPU no registro e o benchmark com câmera em trilho.
- O que é do Deck continua: memória unificada ligada (o upstream desligou por causa de placas de 4 GB no Windows),
  menu do View, clique dos trackpads pela pressão, chacoalhar do Deck, ligações no alto-falante direito, pular vídeo.
  A saída 1280x800 mudou de número no port (6 para 8); os scripts já gravam a nova.

## [1.0.9] - 2026-11-12

### Corrigido
- Objetos perto da câmera trocavam de modelo ou sumiam e voltavam (Kewin, no Deck). A qualidade automática subia o
  nível de detalhe do jogo até 11 e a escala da distância de visão multiplicava todos os níveis. Agora a escala é um
  teto (como na técnica antiga) e a qualidade automática para no nível 4. No especial de neon: média 43,8 FPS (era
  44,2), pior janela 25,8 (era 22,5).

### Adicionado
- O menu do View mostra o ganho medido no Deck: FSR 3.1 Qualidade +2 FPS, Desempenho +5 FPS (+12%).

## [1.0.8] - 2026-11-12

### Adicionado
- **Qualidade automática** no menu do View (Gráficos): com a taxa de quadros abaixo do alvo, o jogo baixa o próprio
  nível de detalhe e devolve quando sobra folga. Desligada, 30, 40, 45 ou 60 FPS; vem em 30 FPS. Na VPS, com alvo
  60, foi de 48 para 61-65 FPS (nível 10).
- **Upscaling FSR 3.1** no menu do View: a cena é desenhada menor e o FSR 3.1 reconstrói em 1280x800. Qualidade
  (67%), Equilibrado (59%) e Desempenho (50%); vem em Qualidade. O ganho no Deck ainda vai ser medido.

### Mudado
- A resolução 16:10 agora é a resolução nativa do port (saída nova 1280x800, interface em 1920x1200 como antes), no
  lugar dos patches de resolução e de tela virtual; a escala e as faixas de LOD saem do patch de distância e vão
  pro port. Era isso que deixava a qualidade dinâmica, o FSR e os ajustes de LOD do menu avançado indisponíveis.
- A resolução nativa e o FSR 3.1 do iss_pc passam a aceitar a versão europeia (CUSA00004 1.07, mesmo executável da
  americana), com a mesma conferência de bytes.

## [1.0.7] - 2026-11-12

### Mudado
- Port atualizado com as correções do iss_pc de HayatoG até 07/11 (merge do ramo `developer`, 2a9aec2): tela
  branca ao absorver um poder (#637), câmera do executável CUSA00004 1.07 (#554), vibração com limite de comandos
  (#508) e chave de vibração no menu avançado, trackpads e vibração do Steam Deck (#723), qualidade dinâmica e
  upscaling FSR 3.1 no renderer v2 (#725, no menu avançado), entre outras.
- O que é do Deck continua igual: heap unificado B+C, coletor que mede só as texturas, clique dos trackpads por
  pressão, chacoalhar do Deck, menu do View. O cache de pipelines segue ligado no Deck (o upstream passou a
  desligar por padrão).

## [1.0.6] - 2026-11-09

### Mudado
- O port agora se chama **Deckport** (marca de todos os ports do Kewin para o Steam Deck): instalador, tela de
  atualização, menu do port (aba Sobre e selo do menu), atalho do instalador, vídeos tutoriais e README. O iss_pc de
  HayatoG e o shadPS4 aparecem nos créditos. O logo segue com o selo STEAMDECK VERSION e o título na Steam segue
  "inFAMOUS Second Son".
- Repositório renomeado para `KewinBR/deckport-infamous-ss` (o endereço antigo redireciona; instalações antigas
  seguem atualizando).

## [1.0.5] - 2026-10-24

### Adicionado
- A tela de atualização mostra o que mudou desde a versão instalada, no idioma do Deck.

## [1.0.4] - 2026-10-24

### Corrigido
- O botão Steam ainda podia travar o Deck em sessões longas. A causa de verdade: os passes nativos do renderer
  guardavam os buffers de comando de cada pico de cena pesada e nunca devolviam (chegava a ~3 GB de memória de vídeo).
  Agora o que sobra acima do necessário volta pro sistema.

## [1.0.3] - 2026-10-24

### Corrigido
- A proteção de memória da 1.0.2 apagava texturas em uso e o jogo engasgava nas batalhas. Agora ela só apaga texturas
  paradas há uns 20 segundos, poucas de cada vez.

## [1.0.2] - 2026-10-24

### Corrigido
- O botão Steam podia travar o Deck depois de um bom tempo de jogo: a memória de vídeo (que no Deck sai da RAM)
  enchia e o menu da Steam não conseguia abrir. Agora o port libera texturas fora de uso quando a memória livre do
  Deck cai abaixo de 1,5 GB.

## [1.0.1] - 2026-10-24

### Corrigido
- A aba Extras (Pular vídeos e Easter Eggs) agora aparece no menu do botão View; antes estava só no menu avançado.

## [1.0.0] - 2026-10-23

### Adicionado
- Instalador para o Modo Desktop do Steam Deck (toque e controle, português e inglês): acha os .pkg do jogo,
  extrai com o pkgx, instala o port e cria o atalho na Steam.
- Logo inFAMOUS SECOND SON + STEAMDECK VERSION (vertical e horizontal) e artes do instalador.
- Icones de botao do Deck no jogo (A, B, X, Y, MENU, PAD), gerados no Deck a partir dos pacotes de texto do jogo, em
  Python puro (15 idiomas em ~20 s).
- Texturas do Deck: minigame do spray (chacoalhar, virar) e tela de controles com os botoes de tras.
- Atalho na Steam com capa, banner, fundo, logo e icone; iniciador com atualizacao automatica.
- Extras > Easter Eggs no menu do port (desligado por padrao). Os arquivos levam so os blocos de textura
  redesenhados; o resto vem do jogo instalado (`ferramentas/tlgpatch.py`).
