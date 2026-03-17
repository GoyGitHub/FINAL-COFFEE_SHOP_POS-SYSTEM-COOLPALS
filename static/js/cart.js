let cart = [];

function addToCart(product) {
    const options = product.options || {};
    const variantKey = buildVariantKey(product.id, options);
    const existing = cart.find(item => item.variantKey === variantKey);
    if (existing) {
        existing.quantity += 1;
    } else {
        cart.push({...product, options, variantKey, quantity: 1});
    }
    updateCart();
}

function buildVariantKey(productId, options) {
    const normalized = {
        size: options.size || "Regular",
        temperature: options.temperature || "Hot",
        sugar: options.sugar || "50%",
        addons: Array.isArray(options.addons) ? options.addons.slice().sort() : []
    };
    return `${productId}|${normalized.size}|${normalized.temperature}|${normalized.sugar}|${normalized.addons.join(",")}`;
}

function removeFromCart(productId) {
    cart = cart.filter(item => item.variantKey !== productId);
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

        const opt = item.options || {};
        const addonText = Array.isArray(opt.addons) && opt.addons.length ? ` • Add-ons: ${opt.addons.join(", ")}` : "";
        const addonsTotal = (parseFloat(opt.addons_total) || 0) > 0 ? ` • +₱${parseFloat(opt.addons_total).toFixed(2)}` : "";
        const optionsText = (opt.size || opt.temperature || opt.sugar || addonText)
            ? `<div style="color:#6b5a52; font-size:0.85rem; margin-top:2px;">
                    ${opt.size ? opt.size : ""}${opt.temperature ? ` • ${opt.temperature}` : ""}${opt.sugar ? ` • Sugar: ${opt.sugar}` : ""}${addonText}${addonsTotal}
               </div>`
            : "";

        const tr = document.createElement("tr");
        tr.innerHTML = `
            <td>
                <div style="font-weight:800;">${item.name}</div>
                ${optionsText}
            </td>
            <td>${item.quantity}</td>
            <td>₱${parseFloat(item.price).toFixed(2)}</td>
            <td><button class="remove-btn" onclick="removeFromCart('${item.variantKey}')">✕</button></td>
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
                price: parseFloat(item.price) || 0,
                options: item.options || {}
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