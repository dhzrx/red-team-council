import React, { useState } from 'react';
import { cn } from '../lib/utils';
import { ChevronRight } from 'lucide-react';

const AnalysisView = ({ analyses, critiques, onNext }) => {
    const [activeTab, setActiveTab] = useState(0);

    return (
        <div className="max-w-6xl mx-auto pb-20">
            <div className="flex items-center justify-between mb-8">
                <h2 className="text-3xl font-bold text-white">Council Analysis</h2>
                <div className="text-sm text-gray-400">
                    Stage 2: Critique & Cross-Examination
                </div>
            </div>

            {/* Tabs */}
            <div className="flex border-b border-[#333] mb-8 overflow-x-auto no-scrollbar">
                {analyses.map((analysis, index) => (
                    <button
                        key={index}
                        className={cn(
                            "py-3 px-6 font-medium text-sm focus:outline-none whitespace-nowrap transition-colors border-b-2",
                            activeTab === index
                                ? "border-red-600 text-red-500"
                                : "border-transparent text-gray-400 hover:text-gray-200 hover:border-gray-700"
                        )}
                        onClick={() => setActiveTab(index)}
                    >
                        {analysis.technique}
                    </button>
                ))}
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
                {/* Main Analysis */}
                <div className="lg:col-span-2 space-y-6">
                    <div className="bg-[#1a1a1a] p-8 rounded-lg border border-[#333]">
                        <div className="flex items-center justify-between mb-6">
                            <h3 className="text-xl font-bold text-white">{analyses[activeTab].technique}</h3>
                            <span className="text-xs bg-[#2a2a2a] text-gray-400 px-2 py-1 rounded border border-[#333]">
                                {analyses[activeTab].model.split('/')[1] || analyses[activeTab].model}
                            </span>
                        </div>
                        <div className="prose prose-invert max-w-none text-gray-300 leading-relaxed whitespace-pre-wrap">
                            {analyses[activeTab].content}
                        </div>
                    </div>
                </div>

                {/* Cross-Critiques Sidebar */}
                <div className="space-y-6">
                    <h4 className="text-lg font-bold text-gray-200 flex items-center gap-2">
                        <span className="w-2 h-2 bg-red-500 rounded-full"></span>
                        Cross-Examination
                    </h4>

                    <div className="space-y-4">
                        {critiques
                            .filter(c => c.target_technique === analyses[activeTab].technique_id || c.target_technique === analyses[activeTab].technique)
                            .map((critique, index) => (
                                <div key={index} className="bg-[#1a1a1a] p-5 rounded-lg border border-red-900/30 relative overflow-hidden">
                                    <div className="absolute top-0 left-0 w-1 h-full bg-red-600/50"></div>
                                    <div className="text-xs font-bold text-red-400 mb-2 uppercase tracking-wider">
                                        Critique by {critique.reviewer.split('/')[1] || critique.reviewer}
                                    </div>
                                    <div className="text-sm text-gray-300 leading-relaxed whitespace-pre-wrap">
                                        {critique.content}
                                    </div>
                                </div>
                            ))}

                        {critiques.filter(c => c.target_technique === analyses[activeTab].technique_id).length === 0 && (
                            <div className="text-sm text-gray-500 italic p-4 border border-dashed border-[#333] rounded-lg text-center">
                                No critiques for this analysis yet.
                            </div>
                        )}
                    </div>
                </div>
            </div>

            {/* Action Bar */}
            <div className="fixed bottom-0 left-64 right-0 p-6 bg-[#0f0f0f]/80 backdrop-blur-sm border-t border-[#2a2a2a] flex justify-end z-10">
                <button
                    onClick={onNext}
                    className="bg-red-600 hover:bg-red-700 text-white font-bold py-3 px-8 rounded-lg shadow-lg shadow-red-900/20 flex items-center gap-2 transition-all"
                >
                    View Synthesis Report
                    <ChevronRight className="w-4 h-4" />
                </button>
            </div>
        </div>
    );
};

export default AnalysisView;
