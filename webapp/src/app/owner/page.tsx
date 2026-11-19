'use client';

import { useState, useEffect } from 'react';

function getStateColor(state: string) {
  switch (state) {
    case 'COMPLETED': return 'bg-green-100 text-green-800';
    case 'IN_PROGRESS': return 'bg-blue-100 text-blue-800';
    case 'READY': return 'bg-yellow-100 text-yellow-800';
    case 'PROPOSED': return 'bg-purple-100 text-purple-800';
    case 'RESULT_SUBMITTED': return 'bg-green-100 text-green-800';
    case 'BLOCKED': return 'bg-red-100 text-red-800';
    default: return 'bg-gray-100 text-gray-800';
  }
}

function OwnerDashboardContent({ fleetData }: { fleetData: any }) {
  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-7xl mx-auto">
        <header className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900">Owner Fleet Dashboard</h1>
          <p className="text-gray-600 mt-2">Real-time fleet visibility - {fleetData.provenance.branch} @ {fleetData.provenance.commit.slice(0,8)}</p>
          <p className="text-sm text-gray-500 mt-1">Last updated: {new Date(fleetData.timestamp).toLocaleString()}</p>
        </header>

        <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
          {/* Stories */}
          <section className="md:col-span-2 lg:col-span-2">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">Story Pool ({fleetData.stories.length})</h2>
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="text-left text-gray-500 border-b">
                    <th className="p-3">ID</th>
                    <th className="p-3">Title</th>
                    <th className="p-3">State</th>
                    <th className="p-3">Assignee</th>
                  </tr>
                </thead>
                <tbody>
                  {fleetData.stories.map((story: any) => (
                    <tr key={story.id} className="border-b hover:bg-gray-50">
                      <td className="p-3 font-mono">{story.id}</td>
                      <td className="p-3 max-w-xs truncate" title={story.title}>{story.title}</td>
                      <td className="p-3">
                        <span className={`px-2 py-1 rounded-full text-xs font-medium ${getStateColor(story.state)}`}>
                          {story.state}
                        </span>
                      </td>
                      <td className="p-3">{story.assignee || '-'}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>

          {/* Roster */}
          <section>
            <h2 className="text-xl font-semibold text-gray-900 mb-4">Roster ({fleetData.roster.length})</h2>
            <div className="space-y-2">
              {fleetData.roster.map((member: any) => (
                <div key={member.id} className="p-3 bg-white rounded-lg border shadow-sm">
                  <p className="font-medium">{member.name}</p>
                  <p className="text-sm text-gray-500">{member.role}</p>
                  <p className="text-xs text-gray-400 font-mono">{member.session}</p>
                </div>
              ))}
            </div>
          </section>

          {/* Mail Summaries */}
          <section className="md:col-span-2 lg:col-span-3">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">Recent Mail ({fleetData.mailSummaries.length})</h2>
            <div className="space-y-2">
              {fleetData.mailSummaries.map((mail: any) => (
                <div
                  key={mail.id}
                  className="p-3 bg-white rounded-lg border shadow-sm hover:bg-gray-50"
                >
                  <div className="flex items-center justify-between">
                    <div className="flex-1 min-w-0">
                      <p className="font-medium truncate">{mail.subject}</p>
                      <p className="text-xs text-gray-500 flex items-center gap-2">
                        <span>{mail.sender}</span>
                        <span>•</span>
                        <span>{new Date(mail.time).toLocaleString()}</span>
                        {mail.ack && (
                          <span className="px-2 py-0.5 bg-green-100 text-green-700 text-xs rounded">
                            ACKed {new Date(mail.ack.time).toLocaleTimeString()}
                          </span>
                        )}
                      </p>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </section>
        </div>
      </div>
    </div>
  );
}

export default function OwnerDashboard() {
  const [fleetData, setFleetData] = useState<any | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    async function fetchFleet() {
      try {
        const res = await fetch('/api/fleet');
        if (!res.ok) throw new Error('Failed to fetch fleet');
        const data = await res.json();
        setFleetData(data);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Unknown error');
      } finally {
        setLoading(false);
      }
    }
    fetchFleet();
    const interval = setInterval(fetchFleet, 30000);
    return () => clearInterval(interval);
  }, []);

  if (loading) return <div className="p-8 text-center">Loading fleet data...</div>;
  if (error) return <div className="p-8 text-center text-red-600">Error: {error}</div>;
  if (!fleetData) return <div className="p-8 text-center">No data</div>;

  return <div className="min-h-screen bg-gray-50 p-8"><OwnerDashboardContent fleetData={fleetData} /></div>;
}