import React from 'react';
import SkillGapGraph from '../components/SkillGapGraph';
import ProgressTracker from '../components/ProgressTracker';
import ReasoningPanel from '../components/ReasoningPanel';

const Dashboard: React.FC = () => {
  const raw = sessionStorage.getItem('analysisResult');
  const result = raw ? JSON.parse(raw) : null;

  if (!result) {
    return <p>No analysis found. Please <a href="/upload">upload</a> first.</p>;
  }

  return (
    <main className="dashboard">
      <h1>Skills Dashboard</h1>
      <SkillGapGraph resumeSkills={result.resume_skills} missingSkills={result.missing_skills} />
      <ProgressTracker learningPath={result.learning_path} />
      <ReasoningPanel explanation={result.explanation} />
      <a className="btn" href="/roadmap">View Full Roadmap →</a>
    </main>
  );
};

export default Dashboard;
