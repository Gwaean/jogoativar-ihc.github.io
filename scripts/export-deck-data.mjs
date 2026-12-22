import fs from 'node:fs';
import {scenes} from '../data/card-scenes.ts';
import {qualities} from '../data/qualities.ts';
const order=JSON.parse(fs.readFileSync('data/deck-order.json','utf8'));
const excluded=new Set(['Um único perfil em toda a galeria.','Sem responsáveis, prazos ou acompanhamento.','Atividades concluídas: não exibidas.','Interesses individuais não são considerados.','Outras características indisponíveis.','Tamanho de texto e cores fixos.']);
const clean=blocks=>blocks.filter(b=>!excluded.has(b.value)).map(b=>b.value==='Arraste com o mouse para navegar. Não há alternativa por teclado.'?{...b,value:'Arraste com o mouse para navegar.'}:b.value==='Imagem sem descrição'?{...b,value:'Abrir imagem'}:b);
fs.writeFileSync('tmp/pdfs/deck.json',JSON.stringify({scenes,qualities,source:JSON.parse(fs.readFileSync('data/ativ-source.json','utf8')),deck:order.map(e=>({...e,app:scenes[e.scene].app,blocks:clean(scenes[e.scene][e.good?'good':'bad'].blocks)}))},null,2));
