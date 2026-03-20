import React from 'react';
import TimelineRoadmap from '../components/TimelineRoadmap';

const RoadmapView: React.FC = () => {
  const raw = sessionStorage.getItem('analysisResult');
  const result = raw ? JSON.parse(raw) : null;

  if (!result) {
    return <p>No roadmap found. Please <a href="/upload">upload</a> first.</p>;
  }

  return (
    <main className="roadmap-view">
      <h1>Your Personalised Learning Roadmap</h1>
      <TimelineRoadmap learningPath={result.learning_path} courses={result.recommended_courses} />
    </main>
  );
};

export default RoadmapView;
