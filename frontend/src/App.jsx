import { useState, useEffect } from 'react';
import axios from 'axios';

// Configure axios base URL
const api = axios.create({
  baseURL: 'http://localhost:8000',
});

function App() {
  const [profile, setProfile] = useState(null);
  const [projects, setProjects] = useState([]);
  const [skills, setSkills] = useState([]);
  const [experience, setExperience] = useState([]);

  const [education, setEducation] = useState([]);
  const [searchQuery, setSearchQuery] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      const [profRes, projRes, skillRes, expRes, eduRes] = await Promise.all([
        api.get('/profile'),
        api.get('/projects'),
        api.get('/skills/top'),
        api.get('/experience'),
        api.get('/education')
      ]);

      setProfile(profRes.data);
      setProjects(projRes.data);
      setSkills(skillRes.data);
      setExperience(expRes.data);
      setEducation(eduRes.data);
    } catch (error) {
      console.error("Error fetching data:", error);
    } finally {
      setLoading(false);
    }
  };

  const handleSearch = async (e) => {
    e.preventDefault();
    if (!searchQuery.trim()) {
      const res = await api.get('/projects');
      setProjects(res.data);
      return;
    }

    // We can use the search endpoint, or filter locally. Let's use the search endpoint for requirements.
    // However, the search endpoint returns names/titles, not full objects. 
    // To fit the UI, let's just filter the full project list for now or refetch projects filtered by skill

    // Using the requirement: GET /projects?skill=... OR GET /search
    // Let's try to simulate a smart search
    try {
      // If it matches a skill, filter by skill
      const skillMatch = skills.find(s => s.name.toLowerCase() === searchQuery.toLowerCase());
      if (skillMatch) {
        const res = await api.get(`/projects?skill=${searchQuery}`);
        setProjects(res.data);
      } else {
        // Fallback to local filter for title/description if the API search is basic
        const res = await api.get('/projects');
        const filtered = res.data.filter(p =>
          p.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
          p.description.toLowerCase().includes(searchQuery.toLowerCase())
        );
        setProjects(filtered);
      }
    } catch (err) {
      console.error(err);
    }
  };

  const seedDatabase = async () => {
    try {
      await api.post('/seed');
      window.location.reload();
    } catch (err) {
      alert("Failed to seed or already seeded");
    }
  }

  if (loading) return <div className="min-h-screen flex items-center justify-center text-blue-500">Loading candidate profile...</div>;

  if (!profile) return (
    <div className="min-h-screen flex flex-col items-center justify-center text-white">
      <p className="mb-4">No profile data found.</p>
      <button onClick={seedDatabase} className="btn btn-primary">Seed Database with Karan's Data</button>
    </div>
  )

  return (
    <div className="min-h-screen p-8 max-w-5xl mx-auto">
      {/* Header */}
      <header className="mb-12 text-center md:text-left md:flex md:items-center md:justify-between animate-fade-in-down">
        <div>
          <h1 className="text-4xl md:text-5xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-purple-500">
            {profile.name}
          </h1>
          <p className="text-xl text-gray-400 mt-2">{profile.bio}</p>
          <div className="mt-4 flex flex-wrap gap-3 justify-center md:justify-start">
            {profile.email && <a href={`mailto:${profile.email}`} className="text-sm bg-slate-800 px-3 py-1 rounded hover:text-blue-400 transition">✉️ {profile.email}</a>}
            <span className="text-sm bg-slate-800 px-3 py-1 rounded text-gray-400">📞 +91-9810943445</span>
            {profile.linkedin_url && <a href={profile.linkedin_url} target="_blank" className="text-sm bg-slate-800 px-3 py-1 rounded hover:text-blue-400 transition">LinkedIn</a>}
          </div>
        </div>
      </header>

      {/* Search */}
      <div className="mb-10">
        <form onSubmit={handleSearch} className="relative">
          <input
            type="text"
            placeholder="Search projects or skills..."
            className="w-full bg-slate-800 border-none rounded-xl py-4 px-6 text-white focus:ring-2 focus:ring-blue-500 shadow-lg placeholder-gray-500"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
          />
          <button type="submit" className="absolute right-3 top-3 btn btn-primary">Search</button>
        </form>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
        {/* Main Content: Projects & Experience */}
        <div className="md:col-span-2 space-y-10">

          {/* Projects */}
          <section>
            <h2 className="text-2xl font-bold mb-6 flex items-center gap-2">
              <span className="text-blue-400">#</span> Projects
            </h2>
            <div className="grid gap-6">
              {projects.map((proj) => (
                <div key={proj.id} className="card group">
                  <div className="flex justify-between items-start">
                    <h3 className="text-xl font-bold group-hover:text-blue-400 transition-colors">{proj.title}</h3>
                    {proj.link && <a href={proj.link} target="_blank" className="text-xs bg-blue-900 text-blue-200 px-2 py-1 rounded">View</a>}
                  </div>
                  <p className="text-gray-400 mt-2 mb-4">{proj.description}</p>
                  <div className="flex flex-wrap gap-2">
                    {proj.skills.map(skill => (
                      <span key={skill.id} className="text-xs bg-slate-700 text-slate-300 px-2 py-1 rounded-full border border-slate-600">
                        {skill.name}
                      </span>
                    ))}
                  </div>
                </div>
              ))}
              {projects.length === 0 && <p className="text-gray-500 italic">No projects matches found.</p>}
            </div>
          </section>

          {/* Experience */}

          <section>
            <h2 className="text-2xl font-bold mb-6 flex items-center gap-2">
              <span className="text-purple-400">#</span> Experience
            </h2>
            <div className="space-y-6">
              {experience.map((exp) => (
                <div key={exp.id} className="relative pl-8 border-l-2 border-slate-700">
                  <div className="absolute -left-[9px] top-0 w-4 h-4 rounded-full bg-blue-500"></div>
                  <h3 className="text-lg font-bold">{exp.role}</h3>
                  <div className="text-blue-400 text-sm mb-2">{exp.company} | {exp.start_date} - {exp.end_date || 'Present'}</div>
                  <p className="text-gray-400 text-sm">{exp.description}</p>
                </div>
              ))}
            </div>
          </section>

          {/* Education */}
          <section>
            <h2 className="text-2xl font-bold mb-6 flex items-center gap-2">
              <span className="text-green-400">#</span> Education
            </h2>
            <div className="space-y-6">
              {education.map((edu) => (
                <div key={edu.id} className="card flex flex-col gap-2">
                  <h3 className="text-lg font-bold">{edu.institution}</h3>
                  <div className="flex justify-between text-sm text-green-400">
                    <span>{edu.degree}</span>
                    <span>{edu.start_date} - {edu.end_date}</span>
                  </div>
                  {edu.grade && <div className="text-sm text-gray-400">Grade: {edu.grade}</div>}
                  {edu.description && <p className="text-gray-400 text-sm mt-2">{edu.description}</p>}
                </div>
              ))}
            </div>
          </section>

        </div>

        {/* Sidebar: Skills */}
        <div className="space-y-8">
          <section className="bg-slate-800/50 p-6 rounded-xl border border-slate-700/50">
            <h2 className="text-xl font-bold mb-4">Top Skills</h2>
            <div className="flex flex-wrap gap-2">
              {skills.map(skill => (
                <span key={skill.id} className="tag bg-blue-500/10 text-blue-400 border border-blue-500/20">
                  {skill.name}
                </span>
              ))}
            </div>
          </section>

          <section className="bg-gradient-to-br from-purple-900/20 to-blue-900/20 p-6 rounded-xl border border-white/5">
            <h3 className="font-bold mb-2 text-gray-300">Quick Actions</h3>
            <div className="space-y-2">
              <button onClick={() => { setSearchQuery('Python'); handleSearch({ preventDefault: () => { } }); }} className="block w-full text-left text-sm text-gray-400 hover:text-white transition">📂 Find Python Projects</button>
              <button onClick={() => { setSearchQuery('Backend'); handleSearch({ preventDefault: () => { } }); }} className="block w-full text-left text-sm text-gray-400 hover:text-white transition">⚡ Show Backend Work</button>
              <a href="http://localhost:8000/docs" target="_blank" className="block w-full text-left text-sm text-green-400 hover:text-green-300 transition">🔌 Open API Docs</a>
            </div>
          </section>
        </div>
      </div>
    </div>
  );
}

export default App;
