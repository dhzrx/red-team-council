import React, { useState, useEffect } from 'react';
import {
    ChevronDown,
    ChevronUp,
    HelpCircle,
    RefreshCw,
    Globe,
    Users,
    Brain,
    Search,
    AlertTriangle,
    TrendingUp,
    Clock,
    Shield,
    Target,
    Rocket,
    Landmark,
    Briefcase
} from 'lucide-react';
import { cn } from '../lib/utils';

const NewSession = ({ onStartAnalysis }) => {
    const [thesis, setThesis] = useState('');
    const [context, setContext] = useState('');
    const [confidence, setConfidence] = useState(7);
    const [isContextOpen, setIsContextOpen] = useState(false);

    const [techniques, setTechniques] = useState([]);
    const [selectedTechniques, setSelectedTechniques] = useState([]);
    const [openCategories, setOpenCategories] = useState(['Assumption Attacks', 'Perspective Shifts']); // Default open
    const [loading, setLoading] = useState(true);

    // Icon mapping for categories/techniques
    const getIcon = (name) => {
        const map = {
            'Load-Bearing Assumptions': HelpCircle,
            'The Update Test': RefreshCw,
            'Survivorship Audit': Globe,
            'Stakeholder Lens': Users,
            'Steelman Opposition': Brain,
            'The Outsider Test': Search,
            'Pre-Mortem': AlertTriangle,
            'Second-Order Effects': TrendingUp,
            'Temporal Inversion': Clock,
            'Black Swan Injection': Shield,
            'The Real Problem': Target
        };
        return map[name] || HelpCircle;
    };

    useEffect(() => {
        fetch('http://localhost:8000/api/techniques')
            .then(res => res.json())
            .then(data => {
                setTechniques(data);
                setLoading(false);
            })
            .catch(err => console.error(err));
    }, []);

    const toggleTechnique = (id) => {
        if (selectedTechniques.includes(id)) {
            setSelectedTechniques(selectedTechniques.filter(t => t !== id));
        } else {
            setSelectedTechniques([...selectedTechniques, id]);
        }
    };

    const toggleCategory = (category) => {
        if (openCategories.includes(category)) {
            setOpenCategories(openCategories.filter(c => c !== category));
        } else {
            setOpenCategories([...openCategories, category]);
        }
    };

    // Group techniques by category
    const groupedTechniques = techniques.reduce((acc, tech) => {
        if (!acc[tech.category]) acc[tech.category] = [];
        acc[tech.category].push(tech);
        return acc;
    }, {});

    // Preset selections
    const applyPreset = (preset) => {
        // Logic to select specific techniques based on preset
        // For MVP, just select a random few or specific ones if we knew IDs
        if (preset === 'founder') {
            // Select specific ones
        }
    };

    return (
        <div className="max-w-3xl mx-auto pb-20">
            <div className="text-center mb-10">
                <h1 className="text-4xl font-bold mb-2">Red Team Council</h1>
                <p className="text-gray-400 text-lg">Stress-test your thinking before reality does.</p>
            </div>

            {/* Thesis Input */}
            <div className="bg-[#1a1a1a] rounded-lg border border-[#333] p-4 mb-4 focus-within:border-red-500 transition-colors">
                <textarea
                    className="w-full bg-transparent text-gray-100 placeholder-gray-500 resize-none focus:outline-none text-lg min-h-[120px]"
                    placeholder="Enter the idea, strategy, or decision you want to challenge..."
                    value={thesis}
                    onChange={(e) => setThesis(e.target.value)}
                />
            </div>

            {/* Context Input (Collapsible) */}
            <div className="mb-6">
                <button
                    onClick={() => setIsContextOpen(!isContextOpen)}
                    className="w-full flex items-center justify-between bg-[#1a1a1a] border border-[#333] px-4 py-3 rounded-lg text-gray-400 hover:text-gray-200 transition-colors"
                >
                    <span>Add Context (Optional)</span>
                    {isContextOpen ? <ChevronUp className="w-4 h-4" /> : <ChevronDown className="w-4 h-4" />}
                </button>

                {isContextOpen && (
                    <div className="mt-2 bg-[#1a1a1a] border border-[#333] rounded-lg p-4 animate-in slide-in-from-top-2">
                        <textarea
                            className="w-full bg-transparent text-gray-100 placeholder-gray-600 resize-none focus:outline-none min-h-[100px]"
                            placeholder="Background information, constraints, goals..."
                            value={context}
                            onChange={(e) => setContext(e.target.value)}
                        />
                    </div>
                )}
            </div>

            {/* Confidence Slider */}
            <div className="bg-[#1a1a1a] border border-[#333] rounded-lg p-6 mb-10">
                <div className="flex justify-between items-center mb-4">
                    <span className="text-gray-300 font-medium">How confident are you in this thesis?</span>
                    <span className="text-xl font-bold text-white">{confidence}</span>
                </div>
                <input
                    type="range"
                    min="1"
                    max="10"
                    value={confidence}
                    onChange={(e) => setConfidence(parseInt(e.target.value))}
                    className="w-full h-2 bg-[#333] rounded-lg appearance-none cursor-pointer accent-red-600"
                />
                <div className="flex justify-between text-xs text-gray-500 mt-2">
                    <span>Pure guess</span>
                    <span>Totally certain</span>
                </div>
            </div>

            {/* Technique Selection Header */}
            <div className="flex justify-between items-end mb-6">
                <h2 className="text-xl font-bold text-white">Select Analysis Techniques</h2>
                <div className="text-sm text-gray-400">
                    <span className="text-white font-bold">{selectedTechniques.length}</span> techniques selected
                    <span className="text-xs ml-1 opacity-60">(3-7 recommended)</span>
                </div>
            </div>

            {/* Quick Presets */}
            <div className="grid grid-cols-3 gap-4 mb-8">
                <button className="flex items-center justify-center gap-2 bg-[#1a1a1a] border border-[#333] hover:border-gray-500 p-3 rounded-lg text-sm font-medium text-gray-300 transition-all">
                    <Rocket className="w-4 h-4 text-yellow-500" />
                    Founder Mode
                </button>
                <button className="flex items-center justify-center gap-2 bg-[#1a1a1a] border border-[#333] hover:border-gray-500 p-3 rounded-lg text-sm font-medium text-gray-300 transition-all">
                    <Landmark className="w-4 h-4 text-blue-500" />
                    Investor Lens
                </button>
                <button className="flex items-center justify-center gap-2 bg-[#1a1a1a] border border-[#333] hover:border-gray-500 p-3 rounded-lg text-sm font-medium text-gray-300 transition-all">
                    <Briefcase className="w-4 h-4 text-purple-500" />
                    Career Decision
                </button>
            </div>

            {/* Technique Categories */}
            <div className="space-y-4">
                {Object.entries(groupedTechniques).map(([category, techs]) => (
                    <div key={category} className="border border-[#333] rounded-lg overflow-hidden bg-[#161616]">
                        <button
                            onClick={() => toggleCategory(category)}
                            className="w-full flex items-center justify-between p-4 bg-[#1a1a1a] hover:bg-[#222] transition-colors"
                        >
                            <span className="font-semibold text-gray-200">{category}</span>
                            {openCategories.includes(category) ? <ChevronUp className="w-4 h-4 text-gray-500" /> : <ChevronDown className="w-4 h-4 text-gray-500" />}
                        </button>

                        {openCategories.includes(category) && (
                            <div className="p-4 grid grid-cols-1 md:grid-cols-3 gap-4 bg-[#111]">
                                {techs.map(tech => {
                                    const Icon = getIcon(tech.name);
                                    const isSelected = selectedTechniques.includes(tech.id);
                                    return (
                                        <div
                                            key={tech.id}
                                            onClick={() => toggleTechnique(tech.id)}
                                            className={cn(
                                                "cursor-pointer p-4 rounded-lg border transition-all duration-200 relative group h-full flex flex-col items-center text-center",
                                                isSelected
                                                    ? "bg-[#2a1a1a] border-red-900/50"
                                                    : "bg-[#1a1a1a] border-[#333] hover:border-gray-600"
                                            )}
                                        >
                                            <div className={cn(
                                                "mb-3 p-3 rounded-full",
                                                isSelected ? "bg-red-900/20 text-red-500" : "bg-[#222] text-gray-400 group-hover:text-gray-200"
                                            )}>
                                                <Icon className="w-6 h-6" />
                                            </div>
                                            <h3 className={cn(
                                                "font-medium text-sm mb-1",
                                                isSelected ? "text-red-400" : "text-gray-200"
                                            )}>
                                                {tech.name}
                                            </h3>
                                            <p className="text-xs text-gray-500 line-clamp-2">
                                                {tech.description}
                                            </p>

                                            {isSelected && (
                                                <div className="absolute top-2 right-2 w-2 h-2 bg-red-500 rounded-full" />
                                            )}
                                        </div>
                                    );
                                })}
                            </div>
                        )}
                    </div>
                ))}
            </div>

            {/* Analyze Button */}
            <div className="fixed bottom-0 left-64 right-0 p-6 bg-[#0f0f0f]/80 backdrop-blur-sm border-t border-[#2a2a2a] flex justify-center z-10">
                <button
                    onClick={() => onStartAnalysis({ thesis, context, techniques: selectedTechniques })}
                    disabled={!thesis.trim() || selectedTechniques.length === 0}
                    className={cn(
                        "w-full max-w-3xl py-4 rounded-lg font-bold text-lg shadow-lg transition-all transform active:scale-[0.99]",
                        !thesis.trim() || selectedTechniques.length === 0
                            ? "bg-[#2a2a2a] text-gray-500 cursor-not-allowed"
                            : "bg-red-600 hover:bg-red-700 text-white shadow-red-900/20"
                    )}
                >
                    Analyze
                </button>
            </div>
        </div>
    );
};

export default NewSession;
