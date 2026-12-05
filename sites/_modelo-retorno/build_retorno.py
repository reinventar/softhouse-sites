import re, html
head = open('head.html').read()
tail = open('tail.html').read()
head = head.replace('<title>Reinventar × Karolaine Ribeiro · Apresentação</title>', '<title>Reinventar × Karolaine Ribeiro · Retorno dos ajustes do site</title>')
head = head.replace('<link rel="icon" href="img/logo.webp">', '<link rel="icon" href="img/logo-kr.webp">')
extra = '''
/* retorno */
.qbox{border-left:4px solid var(--verde);padding:6px 0 6px 26px}
.qbox .mono{font-size:15px;color:#5B6662;display:block;margin-bottom:12px}
.qbox p{margin:0;font-family:'Instrument Serif',serif;font-style:italic;font-size:31px;line-height:1.3;color:#22332B}
.done .mono{font-size:15px;color:var(--teal);display:block;margin-bottom:14px}
.done ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:14px}
.done li{display:flex;gap:14px;font-size:25px;line-height:1.35;font-weight:300}
.done li::before{content:"";flex:none;width:22px;height:22px;margin-top:3px;border-radius:50%;background:var(--verde) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2306140E' stroke-width='3.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 12.5l4 4 8-9'/%3E%3C/svg%3E") center/14px no-repeat}
.num{font-family:'JetBrains Mono',monospace;font-size:16px;letter-spacing:.14em;color:#fff;background:var(--gra);border-radius:999px;padding:9px 16px}
.frame img.fit{object-fit:cover;object-position:top center}
.ev{font-family:'JetBrains Mono',monospace;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:#5B6662}
.list2{display:grid;grid-template-columns:1fr 1fr;gap:26px 40px}
.qa{border-radius:24px;background:#fff;border:1px solid #DCE3DE;padding:28px 30px}
.qa b{display:block;font-size:25px;font-weight:600;margin-bottom:10px;color:var(--gra)}
.qa span{display:block;font-size:21px;line-height:1.42;font-weight:300;color:#33443B}
.pend{border-radius:24px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);padding:28px 30px}
.pend b{display:block;font-size:26px;font-weight:600;margin-bottom:10px}
.pend span{display:block;font-size:21px;line-height:1.42;font-weight:300;color:#B6CFC2}
.pend .who{font-family:'JetBrains Mono',monospace;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--gold);margin-bottom:10px;display:block}
.rule{border-radius:24px;background:#fff;border:1px solid #DCE3DE;padding:30px 32px}
.rule .mono{font-size:14px;color:var(--rosa);display:block;margin-bottom:12px}
.rule b{display:block;font-size:28px;font-weight:600;margin-bottom:10px}
.rule span{display:block;font-size:21px;line-height:1.45;font-weight:300;color:#33443B}
.stat b{display:block;font-size:96px;font-weight:300;letter-spacing:-.03em;color:var(--verde);line-height:1}
.stat span{display:block;font-size:24px;line-height:1.35;color:#B6CFC2;font-weight:300;margin-top:10px}
</style>'''
head = head.replace('</style>', extra, 1)
LOGO = open('logo.svg').read()

def logo(color, x=90, y=80, w=200):
    return f'<div class="logo" data-m="logo" style="left:{x}px;top:{y}px;width:{w}px;color:{color}">{LOGO}</div>'

def topic(num, part, title, ask, done, img, url_label, pos='top center'):
    lis = ''.join(f'<li>{d}</li>' for d in done)
    return f'''<section class="slide light">
{logo('#06140E', 90, 70, 170)}
<div style="left:90px;top:180px;display:flex;gap:16px;align-items:center"><span class="num">{num}</span><span class="tag mono" style="font-size:15px;color:var(--teal)"><i style="background:var(--teal)"></i>{part}</span></div>
<h2 data-m="t" style="left:90px;top:250px;width:640px;font-size:58px;line-height:1.04">{title}</h2>
<div class="qbox" style="left:90px;top:{430 if len(title)<34 else 500}px;width:620px"><span class="mono">O que você pediu</span><p>“{ask}”</p></div>
<div class="done" style="left:90px;bottom:90px;width:640px"><span class="mono">O que fizemos</span><ul>{lis}</ul></div>
<div class="frame" data-m="hero" style="left:800px;top:{(1080-671)//2}px;width:1030px;height:671px"><div class="bar"><i></i><i></i><i></i><span>{url_label}</span></div><img class="fit" src="img/{img}.webp" alt="Print do site: {html.escape(title)}" style="{'object-fit:contain;object-position:center;background:#F6F4EF;padding:30px' if pos=='contain' else 'object-position:'+pos}"></div>
<div class="ev" style="left:800px;top:{(1080-671)//2+690}px">Evidência · como está no site agora</div>
</section>'''

S = []
# 1 capa
S.append(f'''<section class="slide light">
<div class="logo" data-m="logo" style="left:760px;top:470px;width:400px;color:#06140E">{LOGO}</div>
<div class="mono" style="left:0;right:0;top:580px;text-align:center;color:#5B6662">Retorno dos ajustes do site</div>
<div class="mono" style="left:0;right:0;bottom:70px;text-align:center;color:#8FA89A;font-size:14px">Pressione → para começar</div>
</section>''')
# 2 hero
S.append(f'''<section class="slide dark">
<div class="ph kb" data-m="hero" style="left:1080px;top:0;width:840px;height:1080px;border-radius:0"><img src="img/k-corredor.webp" alt="Karolaine Ribeiro" style="object-position:50% 30%"></div>
{logo('#FFFFFF')}
<div class="tag mono" style="left:90px;top:330px"><i></i>Karolaine Ribeiro · Nutrição clínica</div>
<h1 data-m="t" style="left:90px;top:390px;width:900px;font-size:92px">Cada pedido seu, <span class="it" style="color:#3FBF84">no ar</span>.</h1>
<div class="p" style="left:90px;top:640px;width:860px;color:#D6E2DB">Reunimos tudo o que você pediu nos documentos do Drive e mostramos, tópico por tópico, como ficou no site. No final estão as suas perguntas e o que ainda falta para a entrega.</div>
<div class="mono" style="left:90px;top:900px;font-size:16px;color:#8FA89A">karolaine.reinventar.dev</div>
</section>''')
# 3 numbers
S.append(f'''<section class="slide forest">
{logo('#FFFFFF')}
<div class="tag mono" style="left:90px;top:230px"><i></i>Resumo</div>
<h2 data-m="t" style="left:90px;top:290px;width:1500px;font-size:72px">O site hoje, em <span class="it" style="color:#F3C784">números</span>.</h2>
<div class="stat" style="left:90px;top:520px;width:380px"><b>16</b><span>tópicos dos seus documentos, todos no ar</span></div>
<div class="stat" style="left:540px;top:520px;width:380px"><b>8</b><span>serviços, na ordem que você definiu</span></div>
<div class="stat" style="left:990px;top:520px;width:380px"><b>18</b><span>comentários reais do Google em destaque</span></div>
<div class="stat" style="left:1440px;top:520px;width:400px"><b>17</b><span>botões de WhatsApp testados, com mensagem pronta</span></div>
<div class="p" style="left:90px;top:820px;width:1500px;color:#B6CFC2;font-size:26px">Tudo de acordo com o Código de Ética do Nutricionista: sem resultados de pacientes, sem antes e depois e sem marcas de medicamentos.</div>
</section>''')
# divider A
def divider(tag, title, sub):
    return f'''<section class="slide dark">
{logo('#FFFFFF')}
<div class="tag mono" style="left:90px;top:420px"><i></i>{tag}</div>
<h2 data-m="t" style="left:90px;top:480px;width:1500px;font-size:88px">{title}</h2>
<div class="p" style="left:90px;top:680px;width:1100px;color:#B6CFC2">{sub}</div>
</section>'''
S.append(divider('Parte 1 · Documento de atualizações', 'Entregas até <span class="it" style="color:#3FBF84">04/12</span>.', 'Os 5 tópicos do seu documento mais recente: acompanhamentos, aplicativo, tratamento medicamentoso, saúde por completo e LiveClin.'))
U = 'karolaine.reinventar.dev'
S.append(topic('01', 'Atualizações', 'Para quem é cada acompanhamento', 'Varia de acordo com a necessidade, os objetivos e o nível de acompanhamento que cada paciente precisa.',
  ['Os 3 planos com os seus textos: 30 dias (1 consulta), 90 dias (3 consultas) e 180 dias (6 consultas)', 'Subtítulos: “porta de entrada”, “construção de hábitos” e “programa completo”', '90 dias em destaque como “Mais escolhido”'], 'planos', U+' · Acompanhamentos'))
S.append(topic('02', 'Atualizações', 'Aplicativo exclusivo', 'Gostaria de dar mais destaque ao aplicativo, apresentando-o como um diferencial do meu acompanhamento.',
  ['Seção própria: “É o nosso ponto de encontro”', 'As 6 funções: plano, substituições, lista de compras, avaliações, metas e lembretes', 'Plano completo no app em até 24 horas, também no passo 2 do “Como funciona”'], 'app', U+' · Aplicativo'))
S.append(topic('03', 'Atualizações', 'Tratamento medicamentoso para emagrecer', 'Gostaria de substituir o título atual da seção sobre canetas emagrecedoras por esse título.',
  ['Título trocado no card, no menu de objetivos e na faixa de serviços', 'Texto: proteína, massa muscular, adequação nutricional e menos efeitos colaterais', 'Nomes comerciais dos medicamentos não aparecem (veja a regra mais adiante)'], 'servicos2', U+' · Serviços', 'top left'))
S.append(topic('04', 'Atualizações', 'Saúde por completo', 'Gostaria de incluir que meu acompanhamento vai além da elaboração de uma dieta.',
  ['Bloco “Um cuidado que vai além do prato” com o seu texto sobre exames e suplementação', 'Nova pergunta nas Dúvidas: “A nutri pode pedir exames?”'], 'alem', U+' · Sobre', 'contain'))
S.append(topic('05', 'Atualizações', 'Acompanhamento pelo LiveClin', 'Gostaria de explicar como funciona o monitoramento dos pacientes de 90 e 180 dias.',
  ['Bloco “Você não fica sozinha entre as consultas”', 'Check-ins semanais pelo LiveClin nos planos de 90 e 180 dias', 'Suporte pelo WhatsApp destacado nos dois planos'], 'liveclin', U+' · Acompanhamentos', 'contain'))
S.append(divider('Parte 2 · Briefing do site', 'O que você pediu <span class="it" style="color:#3FBF84">no início</span>.', 'Os 9 tópicos do briefing: identidade, público, filosofia, manifesto, sobre, acompanhamentos, serviços, como funciona e perguntas frequentes.'))
S.append(topic('06', 'Briefing', 'Identidade visual e apresentação', 'Pode conter a logo e formação/especialização.',
  ['Sua logo e o CRN-9 23955 no topo de todas as páginas', 'Banner com a sua foto do corredor, com movimento a cada destaque', 'Formação e especialização na seção “Sobre a sua nutri”'], 'hero', U))
S.append(topic('07', 'Briefing', 'Vídeo de apresentação', 'Tenho um vídeo de apresentação, mas os outros ainda não consegui fazer.',
  ['Seu vídeo em alta qualidade (1080p), sem perder nitidez', 'Capa com o seu enquadramento inteiro, sem cortar o rosto', 'Vídeos curtos: sugerimos 3, mas podem entrar depois, quando você quiser'], 'video', U+' · Vídeo'))
S.append(topic('08', 'Briefing', 'Avaliações do Google', 'Vale a pena incluir avaliações do Google ou pedir depoimentos dos clientes?',
  ['Nota 5,0 e as suas 60 avaliações do Google', '18 comentários reais passando em duas faixas', 'Botões “Ver todas no Google” e “Deixe sua avaliação”'], 'avaliacoes', U+' · Avaliações'))
S.append(topic('09', 'Briefing', 'Para quem é', 'Informar que os acompanhamentos são para adolescentes a idosos, homens e mulheres (principalmente mulheres).',
  ['Seção “Um acompanhamento para cada fase da vida”', 'Etiquetas: adolescentes, adultos, idosos, homens e, em destaque, mulheres'], 'paraquem', U+' · Para quem é', 'center'))
S.append(topic('10', 'Briefing', 'Filosofia', 'Alimentação possível, equilibrada, que permite cuidar da saúde e do estético sem deixar de viver.',
  ['O seu texto, palavra por palavra', 'Foto real de comida: salada com frango grelhado', 'A foto sobe com a rolagem, em tela cheia'], 'filosofia', U+' · Filosofia'))
S.append(topic('11', 'Briefing', 'Manifesto', 'Emagrecer não precisa abrir mão de momentos especiais…',
  ['O seu manifesto completo, num bloco de destaque', 'Foto de comida real ao lado'], 'manifesto', U+' · Manifesto', 'center'))
S.append(topic('12', 'Briefing', 'Sobre a sua nutri', 'Acredito em uma nutrição que acolhe, orienta e respeita a individualidade.',
  ['O seu texto, com a foto KAROL-NUTRI-4', 'Formação, especialização e CRN em destaque'], 'sobre', U+' · Sobre'))
S.append(topic('13', 'Briefing', 'Acompanhamentos', '90 dias: está ótimo (é o que eu mais vendo). Incluir 30 dias e 6 meses.',
  ['Os 3 planos, com 90 dias como “Mais escolhido”', 'Fotos que você indicou: KAROL-NUTRI-84 no plano de 30 dias', 'Cena de destaque do plano de 90 dias, que é o que você mais vende'], 'zoom90', U+' · 90 dias'))
S.append(topic('14', 'Briefing', 'Serviços', 'Precisamos de algumas fotos: seria melhor de comida ou simulando conversas e atendimento?',
  ['8 serviços, começando por obesidade, lipedema e menopausa', 'Fotos suas do Drive (obesidade e doenças crônicas) e fotos de comida real', 'Cada card abre o WhatsApp com o nome do serviço'], 'servicos', U+' · Serviços', 'top left'))
S.append(topic('15', 'Briefing', 'Como funciona', 'Avaliação completa, plano construído junto e acompanhamento.',
  ['Os 3 passos com os seus textos', 'Plano no aplicativo em até 24 horas', 'Suporte e ajustes ilimitados durante todo o período contratado'], 'metodo', U+' · Como funciona'))
S.append(topic('16', 'Briefing', 'Perguntas frequentes', 'Convênio, pagamento, primeira consulta, avaliação física e consulta online.',
  ['Todas as suas respostas, inclusive o reembolso pelo plano', 'Pagamento: dinheiro, Pix ou cartão em até 6x', 'Consulta online com a IA de avaliação física declarada, como pede o Código de Ética'], 'faq', U+' · Dúvidas'))
S.append(divider('Parte 3 · Ajustes realizados', 'Ajustes <span class="it" style="color:#3FBF84">realizados</span>.', 'Melhorias feitas no site para facilitar o contato das pacientes.'))
S.append(topic('17', 'Ajuste realizado', 'Qual é o seu objetivo hoje?', 'A paciente escolhe o objetivo e já recebe o caminho certo.',
  ['Os 8 serviços com as mesmas fotos dos cards', 'O botão abre o WhatsApp com o objetivo escolhido'], 'objetivo', U+' · Objetivo'))
S.append(topic('18', 'Ajuste realizado', 'Contato, rota e Instagram', 'Facilitar para a paciente chegar até o consultório.',
  ['Botão “Como chegar” com a rota no Google Maps e mapa do consultório', 'Ícone do Instagram @nutrikarolaineribeiro', 'Formulário que monta a mensagem e envia pelo WhatsApp'], 'contato', U+' · Contato', 'contain'))
# rules
S.append(f'''<section class="slide light">
{logo('#06140E', 90, 70, 170)}
<div class="tag mono" style="left:90px;top:180px;color:var(--rosa)"><i style="background:var(--rosa)"></i>Por que alguns pedidos ficaram de fora</div>
<h2 data-m="t" style="left:90px;top:240px;width:1700px;font-size:64px">Regras que protegem você e o seu <span class="it" style="color:var(--teal)">CRN</span>.</h2>
<div class="rule" style="left:90px;top:420px;width:860px;height:470px"><span class="mono">Medicamentos · Anvisa</span><b>Sem nomes comerciais das canetas</b><span>Mounjaro, Wegovy e similares são medicamentos de venda sob prescrição. A propaganda desses medicamentos só pode ser dirigida a profissionais habilitados a prescrever ou dispensar, nunca ao público em geral (Lei nº 9.294/1996, art. 7º, e RDC Anvisa nº 96/2008). Por isso o site fala em “tratamento medicamentoso para emagrecer” e “canetas emagrecedoras”, sem marcas.</span></div>
<div class="rule" style="left:990px;top:420px;width:840px;height:470px"><span class="mono">Publicidade · CFN</span><b>Sem resultados nem promessas</b><span>O Código de Ética e de Conduta do Nutricionista (Resolução CFN nº 599/2018) proíbe divulgar resultados e imagens de pacientes. Por isso deixamos de fora comentários do Google que citam quilos e medidas, e o site não promete resultado. O novo código (Resolução CFN nº 856/2026, em vigor a partir de 23/01/2027) mantém essas regras e exige declarar o uso de inteligência artificial, o que o site já faz.</span></div>
<div class="mono" style="left:90px;top:930px;font-size:14px;color:#5B6662">Vale confirmar esses pontos com o CRN-9 se tiver alguma dúvida.</div>
</section>''')
# questions
qa = [
 ('Quantos vídeos curtos fazer?', 'Sugerimos 3, mas não é obrigatório agora. Se preferir, o site vai ao ar só com o vídeo de apresentação e incluímos os curtos em outro momento.'),
 ('Avaliações do Google ou depoimentos?', 'Fomos de Google: são avaliações públicas e verificáveis. Usamos 18 das 60, sem nomes, deixando de fora as que citam resultados.'),
 ('Incluir o nome da marca, tipo Mounjaro?', 'Não pode, por causa da regra da Anvisa sobre propaganda de medicamentos com prescrição (slide anterior).'),
 ('Fotos dos serviços: comida ou atendimento?', 'Fizemos um misto: fotos suas do Drive em obesidade e doenças crônicas, e comida de verdade nos outros serviços.'),
 ('A IA de acompanhamento: vídeo ou print?', 'Qualquer um serve, e é opcional. Hoje o site explica o check-in semanal em texto; se quiser, incluímos o print ou vídeo depois.'),
 ('A foto do plano de 30 dias combina?', 'Usamos a KAROL-NUTRI-84, que você indicou, no card de 30 dias. A KAROL-NUTRI-4 foi para o “Sobre”.'),
]
qhtml = ''.join(f'<div class="qa"><b>{q}</b><span>{a}</span></div>' for q, a in qa)
S.append(f'''<section class="slide light">
{logo('#06140E', 90, 70, 170)}
<div class="tag mono" style="left:90px;top:180px;color:var(--teal)"><i style="background:var(--teal)"></i>Suas perguntas</div>
<h2 data-m="t" style="left:90px;top:240px;width:1700px;font-size:64px">O que você perguntou, <span class="it" style="color:var(--teal)">respondido</span>.</h2>
<div class="list2" style="left:90px;top:400px;width:1740px">{qhtml}</div>
</section>''')
# pending
pend = [
 ('Opcional', 'Prints do aplicativo', 'Se fizer sentido agora, usamos na seção “Aplicativo exclusivo”. Se não, incluímos num segundo momento, se você quiser.'),
 ('Com você', 'Os 3 vídeos curtos', 'Sugerimos 3. Se preferir gravar em outro momento, sem problema: incluímos quando você enviar.'),
 ('Opcional', 'Print ou vídeo do LiveClin', 'Para mostrar o check-in semanal. Pode entrar agora ou depois, como você preferir.'),
 ('Com você', 'Revisão técnica das fotos dos serviços', 'Confirmar se cada foto faz sentido clínico para o serviço.'),
 ('Com você', 'Texto do tratamento medicamentoso', 'Trocar “evitar o efeito rebote” por “manter os resultados a longo prazo”, que não soa como promessa?'),
 ('Com você', 'Domínio próprio', 'nutrikarolaineribeiro.com.br precisa ser contratado por você, no seu e-mail, para ser sempre seu. Fazemos juntas na call de terça.'),
]
phtml = ''.join(f'<div class="pend"><span class="who">{w}</span><b>{t}</b><span>{d}</span></div>' for w, t, d in pend)
S.append(f'''<section class="slide forest">
{logo('#FFFFFF')}
<div class="tag mono" style="left:90px;top:180px"><i></i>Pendências para a entrega</div>
<h2 data-m="t" style="left:90px;top:240px;width:1700px;font-size:64px">O que falta para o site ir <span class="it" style="color:#F3C784">ao ar</span>.</h2>
<div class="list2" style="left:90px;top:400px;width:1740px;grid-template-columns:1fr 1fr 1fr">{phtml}</div>
</section>''')
# final
S.append(f'''<section class="slide dark">
<div class="ph kb" data-m="hero" style="left:0;top:0;width:1920px;height:1080px;border-radius:0"><img src="img/k-4.webp" alt="" style="object-position:50% 30%"></div>
<div class="shade"></div>
{logo('#FFFFFF')}
<div class="tag mono" style="left:90px;top:400px"><i></i>Próximo passo</div>
<h2 data-m="t" style="left:90px;top:460px;width:1000px;font-size:96px">Vamos <span class="it" style="color:#3FBF84">publicar</span>?</h2>
<div class="p" style="left:90px;top:640px;width:820px;color:#D6E2DB">Confira o site no link abaixo, mande o que estiver com você e nós cuidamos do resto.</div>
<a class="btn" href="https://karolaine.reinventar.dev" target="_blank" rel="noopener" style="left:90px;top:800px">Ver o site</a>
<div class="mono" style="left:90px;bottom:70px;font-size:15px;color:#8FA89A">Reinventar · reinventar.dev</div>
</section>''')

N = len(S)
body = '\n\n'.join(S)
t = tail.replace('01 / 12', f'01 / {N:02d}')
open('retorno.html','w').write(head+'\n'+body+'\n\n</div></div>\n'+t)
print(N)
