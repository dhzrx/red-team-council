import React, { useState } from 'react';
import Layout from './components/Layout';
import NewSession from './components/NewSession';
import AnalysisView from './components/AnalysisView';
import SynthesisReport from './components/SynthesisReport';

function App() {
  const [stage, setStage] = useState('input'); // input, analysis, synthesis
  const [analysisResults, setAnalysisResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleStartAnalysis = async ({ thesis, context, techniques }) => {
    setLoading(true);
    setStage('analysis');

    try {
      const response = await fetch('http://localhost:8000/api/analyze', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          thesis,
          context,
          techniques,
        }),
      });

      if (!response.ok) {
        throw new Error('Analysis failed');
      }

      const data = await response.json();
      setAnalysisResults(data);
      setLoading(false);
    } catch (err) {
      setError(err.message);
      setLoading(false);
      setStage('input'); // Go back on error
    }
  };

  const handleRestart = () => {
    setStage('input');
    setAnalysisResults(null);
    setError(null);
  };

  return (
    <Layout onNewSession={handleRestart}>
      {error && (
        <div className="bg-red-900/50 border border-red-500 text-red-200 px-4 py-3 rounded relative mb-6" role="alert">
          <strong className="font-bold">Error: </strong>
          <span className="block sm:inline">{error}</span>
          <span className="absolute top-0 bottom-0 right-0 px-4 py-3 cursor-pointer" onClick={() => setError(null)}>
            ×
          </span>
        </div>
      )}

      {stage === 'input' && (
        <NewSession onStartAnalysis={handleStartAnalysis} />
      )}

      {stage === 'analysis' && loading && (
        <div className="flex flex-col items-center justify-center h-[60vh]">
          <div className="relative w-24 h-24 mb-8">
            <div className="absolute inset-0 border-4 border-[#333] rounded-full"></div>
            <div className="absolute inset-0 border-4 border-red-600 rounded-full border-t-transparent animate-spin"></div>
          </div>
          <h2 className="text-2xl font-bold text-white mb-2">The Council is Deliberating</h2>
          <p className="text-gray-400">Assigning techniques, generating critiques, and cross-examining...</p>
        </div>
      )}

      {stage === 'analysis' && !loading && analysisResults && (
        <AnalysisView
          analyses={analysisResults.analyses}
          critiques={analysisResults.critiques}
          onNext={() => setStage('synthesis')}
        />
      )}

      {stage === 'synthesis' && analysisResults && (
        <SynthesisReport
          report={analysisResults.synthesis}
          onRestart={handleRestart}
        />
      )}
    </Layout>
  );
}

export default App;
