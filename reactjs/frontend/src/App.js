import React, { useEffect, useState } from "react";

function App() {

  // State to store API data
  const [students, setStudents] = useState([]);

  // Fetch data on page load
  useEffect(() => {

    fetch("http://127.0.0.1:8000/students")
      .then((response) => response.json())
      .then((data) => {
        setStudents(data);
      })
      .catch((error) => {
        console.error("Error fetching data:", error);
      });

  }, []);

  return (
    <div style={{ padding: "20px" }}>
      <h1>Students List</h1>

      <ul>
        {students.map((student) => (
          <li key={student.id}>
            {student.name} - {student.course}
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;