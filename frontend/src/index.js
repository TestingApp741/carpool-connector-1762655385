import React from 'react';
import ReactDOM from 'react-dom';
import App from './App';
import './index.css';

const rootElement = document.getElementById('root');

const renderApp = () => {
  try {
    ReactDOM.render(
      <React.StrictMode>
        <App />
      </React.StrictMode>,
      rootElement
    );
  } catch (error) {
    console.error('Error rendering the application:', error);
    // Optionally, display a user-friendly error message
    rootElement.innerHTML = '<h1>Something went wrong. Please try again later.</h1>';
  }
};

if (rootElement) {
  renderApp();
} else {
  console.error('Root element not found. Ensure the HTML file has a div with id "root".');
}

// index.css
body {
  margin: 0;
  font-family: 'Arial', sans-serif;
  background-color: #f4f4f4;
  color: #333;
}

h1, h2, h3, h4, h5, h6 {
  margin: 0;
  padding: 0;
}

#root {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  padding: 20px;
}

button {
  background-color: #007bff;
  color: white;
  border: none;
  border-radius: 8px;
  padding: 10px 20px;
  cursor: pointer;
  transition: background-color 0.3s ease;
}

button:hover {
  background-color: #0056b3;
}

input, textarea {
  border: 1px solid #ccc;
  border-radius: 8px;
  padding: 10px;
  width: 100%;
  max-width: 400px;
  margin: 10px 0;
}

input:focus, textarea:focus {
  border-color: #007bff;
  outline: none;
}

.container {
  background-color: white;
  border-radius: 12px;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
  padding: 20px;
  width: 100%;
  max-width: 600px;
  margin: 20px auto;
  transition: transform 0.2s;
}

.container:hover {
  transform: scale(1.02);
}