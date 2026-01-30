import { useState } from 'react'
import axios from 'axios'
import './App.css'

function App() {
  const [question, setQuestion] = useState('')
  const [category, setCategory] = useState('sorting_searching')
  const [pattern, setPattern] = useState('binary_search')
  const [difficulty, setDifficulty] = useState('easy')
  const [loading, setLoading] = useState(false)
  const [plan, setPlan] = useState(null)
  const [error, setError] = useState(null)
  const [questionError, setQuestionError] = useState(null)

  const handleGenerate = async () => {
    if (!question.trim()) {
      setQuestionError("Please enter a question to generate a plan.")
      return
    }

    setLoading(true)
    setQuestionError(null)
    setError(null)
    setPlan(null)

    try {
      // In a real environment, you might need to configure the base URL
      // For now, we assume the backend is running on localhost:8000
      const response = await axios.post('http://localhost:8000/generate', {
        question,
        category,
        pattern,
        difficulty
      })
      setPlan(response.data)
    } catch (err) {
      console.error(err)
      setError("Failed to generate plan. Ensure the backend is running.")
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="container">
      <h1>🤖 DSA Tutor AI</h1>
      <p>Generate a structured teaching plan for Data Structures and Algorithms problems.</p>

      <div className="input-group">
        <label htmlFor="category-select">Category</label>
        <select id="category-select" value={category} onChange={(e) => setCategory(e.target.value)}>
          <option value="sorting_searching">Sorting & Searching</option>
          <option value="dynamic_programming">Dynamic Programming</option>
          <option value="graphs">Graphs</option>
          <option value="trees">Trees</option>
          <option value="arrays_strings">Arrays & Strings</option>
        </select>
      </div>

      <div className="input-group">
        <label htmlFor="pattern-input">Pattern</label>
        <input
          id="pattern-input"
          type="text"
          value={pattern}
          onChange={(e) => setPattern(e.target.value)}
        />
      </div>

      <div className="input-group">
        <label htmlFor="difficulty-select">Difficulty</label>
        <select id="difficulty-select" value={difficulty} onChange={(e) => setDifficulty(e.target.value)}>
          <option value="easy">Easy</option>
          <option value="medium">Medium</option>
          <option value="hard">Hard</option>
        </select>
      </div>

      <div className="input-group">
        <label htmlFor="question-textarea">
          Question <span style={{ color: 'red' }} aria-hidden="true">*</span>
        </label>
        <textarea
          id="question-textarea"
          value={question}
          onChange={(e) => {
            setQuestion(e.target.value)
            if (questionError) setQuestionError(null)
          }}
          placeholder="Explain binary search algorithm..."
          aria-invalid={!!questionError}
          aria-describedby={questionError ? "question-error" : undefined}
          style={questionError ? { borderColor: 'red' } : {}}
        />
        {questionError && (
          <div
            id="question-error"
            className="error-message"
            role="alert"
            style={{ fontSize: '0.9rem', marginTop: '0.25rem' }}
          >
            {questionError}
          </div>
        )}
      </div>

      <button className="primary-btn" onClick={handleGenerate} disabled={loading}>
        {loading ? 'Generating...' : 'Generate Teaching Plan'}
      </button>

      {error && <div className="error-message">{error}</div>}

      {plan && (
        <div className="plan-container">
          <h2>Teaching Plan</h2>
          <div style={{marginBottom: '1rem', padding: '1rem', backgroundColor: '#eef', borderRadius: '4px'}}>
             <strong>Problem Type:</strong> {plan.problem_type}
          </div>

          <div className="steps-list">
            {plan.steps.map((step) => (
              <div key={step.id} className="step-card">
                <div className="step-header">
                  <span className="step-title">Step {step.id}</span>
                  <span className="step-type">{step.type}</span>
                </div>
                <div className="step-task">
                  {step.task}
                </div>
                {step.context_needed && step.context_needed.length > 0 && (
                  <div className="step-context">
                    <strong>Context needed:</strong> {step.context_needed.join(', ')}
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}

export default App
