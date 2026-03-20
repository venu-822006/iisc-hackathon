// API Base Configuration
const API_BASE = 'http://localhost:8000/api';

// --- Authentication UI Logic ---
const loginForm = document.getElementById('login-form');
const signupForm = document.getElementById('signup-form');

if (loginForm) {
    loginForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const email = document.getElementById('email').value;
        const password = document.getElementById('password').value;
        
        try {
            const res = await fetch(`${API_BASE}/auth/login`, {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({email, password})
            });
            const data = await res.json();
            if (res.ok) {
                localStorage.setItem('token', data.access_token);
                window.location.href = 'dashboard.html';
            } else {
                alert(data.detail || 'Login failed');
            }
        } catch (err) {
            console.error(err);
        }
    });
}

if (signupForm) {
    signupForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const email = document.getElementById('email').value;
        const password = document.getElementById('password').value;
        
        try {
            const res = await fetch(`${API_BASE}/auth/signup`, {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({email, password})
            });
            const data = await res.json();
            if (res.ok) {
                localStorage.setItem('token', data.access_token);
                window.location.href = 'dashboard.html';
            } else {
                alert(data.detail || 'Signup failed');
            }
        } catch (err) {
            console.error(err);
        }
    });
}

// --- Dashboard Logic ---
const logoutBtn = document.getElementById('logout-btn');
if (logoutBtn) {
    logoutBtn.addEventListener('click', () => {
        localStorage.removeItem('token');
        window.location.href = 'login.html';
    });
    
    // Check auth
    if (!localStorage.getItem('token')) {
        window.location.href = 'login.html';
    }
}

const analyzeForm = document.getElementById('analyze-form');
let radarChartInstance = null;

if (analyzeForm) {
    analyzeForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const resumeFile = document.getElementById('resume').files[0];
        const jobDesc = document.getElementById('job_description').value;
        const token = localStorage.getItem('token');
        
        const formData = new FormData();
        formData.append('resume', resumeFile);
        formData.append('job_description', jobDesc);
        
        document.getElementById('loading').classList.remove('hidden');
        document.getElementById('results-section').classList.add('hidden');
        
        try {
            const res = await fetch(`${API_BASE}/analyze`, {
                method: 'POST',
                headers: {
                    'Authorization': `Bearer ${token}`
                },
                body: formData
            });
            
            const data = await res.json();
            
            if (res.ok) {
                renderResults(data);
            } else {
                alert(data.detail || 'Analysis failed');
            }
        } catch (err) {
            console.error(err);
            alert('Failed to connect to the server.');
        } finally {
            document.getElementById('loading').classList.add('hidden');
        }
    });
}

function renderResults(data) {
    document.getElementById('results-section').classList.remove('hidden');
    
    // 1. Missing Skills List
    const missingList = document.getElementById('missing-skills-list');
    missingList.innerHTML = '';
    data.missing_skills.forEach(skill => {
        const li = document.createElement('li');
        li.textContent = skill;
        missingList.appendChild(li);
    });
    
    // 2. Learning Roadmap
    const timeline = document.getElementById('learning-timeline');
    timeline.innerHTML = '';
    data.learning_path.forEach((step, idx) => {
        const div = document.createElement('div');
        div.className = 'timeline-step';
        div.innerHTML = `
            <div class="step-number">${idx + 1}</div>
            <div class="step-content">
                <h4>Learn: ${step.skill}</h4>
            </div>
        `;
        timeline.appendChild(div);
    });
    
    // 3. Recommended Courses
    const coursesList = document.getElementById('courses-list');
    coursesList.innerHTML = '';
    data.recommended_courses.forEach(course => {
        const div = document.createElement('div');
        div.className = 'course-card';
        div.innerHTML = `
            <h4>${course.title}</h4>
            <p>Platform: ${course.platform}</p>
            <a href="${course.url}" target="_blank" class="btn secondary-btn small">View Course</a>
        `;
        coursesList.appendChild(div);
    });
    
    // 4. LLM Explanation
    document.getElementById('explanation-text').textContent = data.explanation;
    
    // 5. Radar Chart
    renderRadarChart(data.resume_skills, data.missing_skills);
}

function renderRadarChart(resumeSkills, missingSkills) {
    const ctx = document.getElementById('skillRadarChart').getContext('2d');
    
    if (radarChartInstance) {
        radarChartInstance.destroy();
    }
    
    // We'll show all combined skills on the radar.
    // Existing skills get high value (e.g., 5), missing get low (e.g., 1)
    const labels = [...resumeSkills, ...missingSkills];
    const dataPoints = [
        ...resumeSkills.map(() => 5),
        ...missingSkills.map(() => 1)
    ];
    
    radarChartInstance = new Chart(ctx, {
        type: 'radar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Skill Proficiency (Estimated)',
                data: dataPoints,
                backgroundColor: 'rgba(54, 162, 235, 0.2)',
                borderColor: 'rgb(54, 162, 235)',
                pointBackgroundColor: 'rgb(54, 162, 235)',
                pointBorderColor: '#fff',
                pointHoverBackgroundColor: '#fff',
                pointHoverBorderColor: 'rgb(54, 162, 235)'
            }]
        },
        options: {
            scales: {
                r: {
                    angleLines: { color: 'rgba(255,255,255,0.1)' },
                    grid: { color: 'rgba(255,255,255,0.1)' },
                    pointLabels: { color: '#e0e0e0' },
                    ticks: { display: false }
                }
            },
            plugins: {
                legend: { labels: { color: '#e0e0e0' } }
            }
        }
    });
}
