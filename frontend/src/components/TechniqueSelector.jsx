import React, { useState, useEffect } from 'react';

const TechniqueSelector = ({ onNext, onBack }) => {
    const [techniques, setTechniques] = useState([]);
    const [selectedTechniques, setSelectedTechniques] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        // Fetch techniques from backend
        fetch('http://localhost:8000/api/techniques')
            .then(res => res.json())
            .then(data => {
                setTechniques(data);
                // Default selection: select first 5 or specific ones if marked as default in backend
                // For now, just select the first 5
                setSelectedTechniques(data.slice(0, 5).map(t => t.id));
                setLoading(false);
            })
            .catch(err => {
                console.error("Failed to fetch techniques:", err);
                setLoading(false);
            });
    }, []);

    const toggleTechnique = (id) => {
        if (selectedTechniques.includes(id)) {
            setSelectedTechniques(selectedTechniques.filter(t => t !== id));
        } else {
            setSelectedTechniques([...selectedTechniques, id]);
        }
    };

    const handleSubmit = () => {
        onNext(selectedTechniques);
    };

    if (loading) return <div className="text-center p-10">Loading techniques...</div>;

    return (
        <div className="max-w-6xl mx-auto p-6 bg-white rounded-lg shadow-md">
            <h2 className="text-2xl font-bold mb-4 text-gray-800">Stage 2: Select Red Team Techniques</h2>
            <p className="mb-6 text-gray-600">Choose the analytical lenses the council will use to critique your thesis.</p>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mb-8">
                {techniques.map(tech => (
                    <div
                        key={tech.id}
                        className={`border rounded-lg p-4 cursor-pointer transition-all duration-200 ${selectedTechniques.includes(tech.id)
                                ? 'border-blue-500 bg-blue-50 shadow-md transform scale-105'
                                : 'border-gray-200 hover:border-blue-300'
                            }`}
                        onClick={() => toggleTechnique(tech.id)}
                    >
                        <div className="flex justify-between items-start mb-2">
                            <h3 className="font-bold text-gray-800">{tech.name}</h3>
                            {selectedTechniques.includes(tech.id) && (
                                <span className="text-blue-600">✓</span>
                            )}
                        </div>
                        <p className="text-sm text-gray-600">{tech.description}</p>
                    </div>
                ))}
            </div>

            <div className="flex justify-between">
                <button
                    onClick={onBack}
                    className="bg-gray-300 hover:bg-gray-400 text-gray-800 font-bold py-2 px-4 rounded focus:outline-none focus:shadow-outline"
                >
                    Back
                </button>
                <button
                    onClick={handleSubmit}
                    disabled={selectedTechniques.length === 0}
                    className={`font-bold py-2 px-4 rounded focus:outline-none focus:shadow-outline ${selectedTechniques.length === 0
                            ? 'bg-gray-400 cursor-not-allowed'
                            : 'bg-red-600 hover:bg-red-700 text-white'
                        }`}
                >
                    Start Red Team Analysis ({selectedTechniques.length})
                </button>
            </div>
        </div>
    );
};

export default TechniqueSelector;
