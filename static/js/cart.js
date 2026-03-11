let cart = [];

function addToCart(product) {
    const existing = cart.find(item => item.id === product.id);
    if (existing) {
        existing.quantity += 1;
    } else {
        cart.push({...product, quantity: 1});
    }
    updateCart();
}

function removeFromCart(productId) {
    cart = cart.filter(item => item.id !== productId);
    updateCart();
}

function updateCart() {
    const cartBody = document.getElementById("cart-body");
    const cartTable = document.getElementById("cart-table");
    const cartEmpty = document.getElementById("cart-empty");
    const cartSummary = document.getElementById("cart-summary");
    
    if (cart.length === 0) {
        cartTable.style.display = "none";
        cartSummary.style.display = "none";
        cartEmpty.style.display = "block";
        return;
    }

    cartTable.style.display = "table";
    cartSummary.style.display = "block";
    cartEmpty.style.display = "none";

    cartBody.innerHTML = "";

    let total = 0;

    cart.forEach(item => {
        const price = parseFloat(item.price) || 0;
        const quantity = parseInt(item.quantity) || 0;
        const subtotal = price * quantity;
        total += subtotal;

        const tr = document.createElement("tr");
        tr.innerHTML = `
            <td>${item.name}</td>
            <td>${item.quantity}</td>
            <td>₱${parseFloat(item.price).toFixed(2)}</td>
            <td><button class="remove-btn" onclick="removeFromCart(${item.id})">✕</button></td>
        `;
        cartBody.appendChild(tr);
    });

    document.getElementById("total").innerText = "₱" + parseFloat(total).toFixed(2);
}

document.addEventListener("DOMContentLoaded", function() {
    const checkoutBtn = document.getElementById("checkout-btn");
    if (checkoutBtn) {
        checkoutBtn.addEventListener("click", () => {
            if (cart.length === 0) {
                alert("Cart is empty!");
                return;
            }

            const paymentMethod = document.getElementById("payment-method").value;

            // Ensure prices are numbers before sending
            const cartItems = cart.map(item => ({
                id: item.id,
                name: item.name,
                quantity: parseInt(item.quantity) || 0,
                price: parseFloat(item.price) || 0
            }));

            fetch("/api/order", {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({
                    items: cartItems,
                    payment_method: paymentMethod
                })
            })
            .then(res => res.json())
            .then(data => {
                if (data.error) {
                    alert("Error: " + data.error);
                } else {
                    alert("✓ Order completed!\nReceipt #: " + data.receipt_number);
                    cart = [];
                    updateCart();
                }
            })
            .catch(err => {
                console.error(err);
                alert("Error processing order!");
            });
        });
    }
});