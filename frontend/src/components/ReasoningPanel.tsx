import React, { useState } from 'react';

interface Props { explanation: string; }

const ReasoningPanel: React.FC<Props> = ({ explanation }) => {
  const [open, setOpen] = useState(false);
  return (
    <section className="reasoning-panel">
      <button onClick={() => setOpen(!open)}>
        {open ? '▾' : '▸'} Why this roadmap?
      </button>
      {open && <p className="explanation">{explanation}</p>}
    </section>
  );
};

export default ReasoningPanel;
