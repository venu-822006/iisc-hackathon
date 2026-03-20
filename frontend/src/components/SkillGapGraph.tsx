import React from 'react';

interface Props { resumeSkills: string[]; missingSkills: string[]; }

const SkillGapGraph: React.FC<Props> = ({ resumeSkills, missingSkills }) => (
  <section className="skill-gap-graph">
    <h2>Skill Analysis</h2>
    <div className="skill-columns">
      <div className="have">
        <h3>✅ You Have</h3>
        {resumeSkills.map(s => <span key={s} className="tag green">{s}</span>)}
      </div>
      <div className="missing">
        <h3>❌ Gaps</h3>
        {missingSkills.map(s => <span key={s} className="tag red">{s}</span>)}
      </div>
    </div>
  </section>
);

export default SkillGapGraph;
