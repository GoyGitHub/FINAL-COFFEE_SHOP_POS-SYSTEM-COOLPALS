const menuItems = [
    {id: 1, name: "Espresso", price: 100},
    {id: 2, name: "Americano", price: 110},
    {id: 3, name: "Latte", price: 120},
    {id: 4, name: "Cappuccino", price: 130},
    {id: 5, name: "Mocha", price: 140},
    {id: 6, name: "Croissant", price: 90},
    {id: 7, name: "Cheesecake", price: 120}
];

function loadMenu() {
    const menuDiv = document.getElementById("menu-items");
    menuDiv.innerHTML = "";

    menuItems.forEach(item => {
        const div = document.createElement("div");
        div.className = "menu-item";
        div.innerHTML = `
            <span>${item.name} - PHP ${item.price}</span>
            <button onclick='addToCart(${JSON.stringify(item)})'>Add</button>
        `;
        menuDiv.appendChild(div);
    });
}

window.onload = loadMenu;