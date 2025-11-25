import React from 'react';
import ReactMarkdown from 'react-markdown';
import { RefreshCw, Download } from 'lucide-react';

const SynthesisReport = ({ report, onRestart }) => {
    return (
        <div className="max-w-4xl mx-auto pb-20">
            <div className="text-center mb-12">
                <div className="inline-block p-3 bg-red-900/20 rounded-full mb-4">
                    <div className="w-3 h-3 bg-red-500 rounded-full animate-pulse"></div>
                </div>
                <h1 className="text-4xl font-bold text-white mb-2">Red Team Report</h1>
                <p className="text-gray-400">Synthesized Adversarial Analysis</p>
            </div>

            <div className="bg-[#1a1a1a] rounded-xl border border-[#333] overflow-hidden shadow-2xl">
                {/* Report Header */}
                <div className="bg-[#222] px-8 py-4 border-b border-[#333] flex justify-between items-center">
                    <span className="text-xs font-mono text-gray-500">CONFIDENTIAL // RED TEAM EYES ONLY</span>
                    <button className="text-gray-400 hover:text-white transition-colors">
                        <Download className="w-4 h-4" />
                    </button>
                </div>

                {/* Report Content */}
                <div className="p-10 prose prose-invert prose-red max-w-none">
                    <ReactMarkdown
                        components={{
                            h1: ({ node, ...props }) => <h1 className="text-2xl font-bold text-white mt-8 mb-4 border-b border-[#333] pb-2" {...props} />,
                            h2: ({ node, ...props }) => <h2 className="text-xl font-bold text-red-400 mt-8 mb-4" {...props} />,
                            h3: ({ node, ...props }) => <h3 className="text-lg font-bold text-gray-200 mt-6 mb-3" {...props} />,
                            ul: ({ node, ...props }) => <ul className="list-disc list-outside ml-6 space-y-2 text-gray-300" {...props} />,
                            li: ({ node, ...props }) => <li className="pl-1" {...props} />,
                            p: ({ node, ...props }) => <p className="text-gray-300 leading-relaxed mb-4" {...props} />,
                            strong: ({ node, ...props }) => <strong className="text-white font-semibold" {...props} />,
                        }}
                    >
                        {report}
                    </ReactMarkdown>
                </div>
            </div>

            <div className="mt-12 flex justify-center">
                <button
                    onClick={onRestart}
                    className="bg-[#2a2a2a] hover:bg-[#333] text-white font-bold py-3 px-6 rounded-lg border border-[#333] flex items-center gap-2 transition-all"
                >
                    <RefreshCw className="w-4 h-4" />
                    Start New Session
                </button>
            </div>
        </div>
    );
};

export default SynthesisReport;
