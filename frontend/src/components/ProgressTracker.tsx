import React from 'react';

interface Step { skill: string; }
interface Props { learningPath: Step[]; }

const ProgressTracker: React.FC<Props> = ({ learningPath }) => (
  <section className="progress-tracker">
    <h2>Progress</h2>
    <p>{learningPath.length} skills to master</p>
    <div className="progress-bar">
      <div className="progress-fill" style={{ width: '0%' }} />
    </div>
  </section>
);

export default ProgressTracker;
