import React from 'react';

interface Step { skill: string; }
interface Course { title: string; platform: string; url: string; }
interface Props { learningPath: Step[]; courses: Course[]; }

const TimelineRoadmap: React.FC<Props> = ({ learningPath, courses }) => (
  <section className="timeline-roadmap">
    <h2>Learning Timeline</h2>
    <ol className="timeline">
      {learningPath.map((step, i) => {
        const course = courses[i];
        return (
          <li key={step.skill} className="timeline-item">
            <span className="step-number">{i + 1}</span>
            <div>
              <strong>{step.skill}</strong>
              {course && (
                <a href={course.url} target="_blank" rel="noreferrer">
                  &nbsp;→ {course.title} ({course.platform})
                </a>
              )}
            </div>
          </li>
        );
      })}
    </ol>
  </section>
);

export default TimelineRoadmap;
