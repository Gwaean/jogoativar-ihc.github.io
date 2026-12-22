import {scenes,type Block} from './card-scenes';
import order from './deck-order.json';
// Remove comentários de análise que haviam sido colocados dentro das telas.
// Os erros e as escolhas de design observáveis continuam presentes.
const annotations=new Set([
'Um único perfil em toda a galeria.',
'Sem responsáveis, prazos ou acompanhamento.',
'Atividades concluídas: não exibidas.',
'Interesses individuais não são considerados.',
'Outras características indisponíveis.',
'Tamanho de texto e cores fixos.'
]);
export function playerBlocks(index:number,good:boolean):Block[]{return scenes[index][good?'good':'bad'].blocks.filter(b=>!annotations.has(b.value||'')).map(b=>{
if(b.value==='Arraste com o mouse para navegar. Não há alternativa por teclado.')return {...b,value:'Arraste com o mouse para navegar.'};
if(b.value==='Imagem sem descrição')return {...b,value:'Abrir imagem'};
return b;
})}
export const playerDeck=order.map(e=>({...e,app:scenes[e.scene].app,blocks:playerBlocks(e.scene,e.good)}));
