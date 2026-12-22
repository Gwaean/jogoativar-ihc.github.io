export default function Pontuacao() {
  return <section className="pontuacao" aria-label="Pontuação por rodada">
    <h2>Até 10 pontos por grupo</h2>
    <p>A qualidade no topo da carta orienta a análise. Citar seu nome ou sua cor não vale ponto.</p>
    <div className="curriculum">
      <article>
        <h3>Investigação · até 6 pontos</h3>
        <p>Antes da discussão coletiva, registrem duas interfaces. Cada critério vale 1 ponto por interface.</p>
        <ol>
          <li>Identificar um acerto ou problema de design.</li>
          <li>Apontar uma evidência concreta na tela que sustente a análise.</li>
          <li>Explicar como essa escolha afeta quem usa a interface, considerando a qualidade da carta.</li>
        </ol>
      </article>
      <article>
        <h3>Conclusão · até 4 pontos</h3>
        <p>Após a discussão, o grupo ganha 1 ponto por critério.</p>
        <ol>
          <li>Explicar por que manteve, ampliou ou reviu a análise.</li>
          <li>Retomar uma evidência ou um argumento da discussão.</li>
          <li>Propor uma mudança específica ou indicar o que manter.</li>
          <li>Explicar como a proposta beneficia quem usa a interface.</li>
        </ol>
      </article>
    </div>
    <p>Somem os pontos das rodadas combinadas. Vence o grupo com maior pontuação. Em caso de empate, a vitória é compartilhada.</p>
  </section>;
}
