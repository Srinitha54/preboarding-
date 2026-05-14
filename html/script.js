const button = document.getElementById("fetchBtn");
const resultDiv = document.getElementById("result");

button.addEventListener("click", fetchUsers);

function fetchUsers() {

    resultDiv.innerHTML = "Loading...";

    fetch("https://jsonplaceholder.typicode.com/users")
        .then(response => response.json())
        .then(users => {

            resultDiv.innerHTML = "";

            users.forEach(user => {

                const userDiv = document.createElement("div");

                userDiv.classList.add("user");

                userDiv.innerHTML = `
                    <h3>${user.name}</h3>
                    <p>Email: ${user.email}</p>
                    <p>City: ${user.address.city}</p>
                `;

                resultDiv.appendChild(userDiv);
            });
        })
        .catch(error => {
            resultDiv.innerHTML = "Error fetching data";
            console.error(error);
        });
}