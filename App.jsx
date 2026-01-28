import { useState } from "react"
import "./App.css"

function App() {
  const [response, setResponse] = useState("")
  const [question, setQuestion] = useState("")

  const askOracle = async () => {
  setResponse("Summoning...")

  const res = await fetch("http://127.0.0.1:8000/oracle", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text: question })
  })

  const data = await res.json()
  typeEffect(data.response)
}

const typeEffect = (text) => {
  let i = 0
  setResponse("")
  const interval = setInterval(() => {
    setResponse((prev) => prev + text.charAt(i))
    i++
    if (i >= text.length) clearInterval(interval)
  }, 40)
}

  return (
    <div className="container">
      <h1>The Signal</h1>

      <input
        className="input"
        placeholder="Ask the signal..."
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
      />

      <button onClick={askOracle}>
        Ask The Signal
      </button>

      <p className="response">{response}</p>
    </div>
  )
}

export default App
