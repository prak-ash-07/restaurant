let selectedItems = [];

document.addEventListener("DOMContentLoaded", () => {
    loadTables();
    loadMenu();
});

/* ================= TABLES ================= */

function loadTables() {
    fetch('/api/tables/')
        .then(res => res.json())
        .then(data => {
            const select = document.getElementById('tableSelect');
            select.innerHTML = `<option value="">-- Select Table --</option>`;

            data.forEach(table => {
                if (table.status === 'available') {
                    select.innerHTML += `
                        <option value="${table.id}">
                            Table ${table.table_number} (Cap ${table.capacity})
                        </option>
                    `;
                }
            });
        });
}

/* ================= MENU ================= */

function loadMenu() {
    fetch('/api/menu/')
        .then(res => res.json())
        .then(data => {
            const container = document.getElementById('menuContainer');
            container.innerHTML = "";

            const grouped = {};

            data.forEach(item => {
                if (!grouped[item.category]) grouped[item.category] = [];
                grouped[item.category].push(item);
            });

            for (let category in grouped) {
                container.innerHTML += `
                    <h6 class="mt-3 text-primary">${category.toUpperCase()}</h6>
                `;

                grouped[category].forEach(item => {
                    container.innerHTML += `
                        <div class="border rounded p-2 mb-1 d-flex align-items-center"
                             style="max-width:420px;">
                            <div class="flex-grow-1">
                                <strong>${item.name}</strong>
                                <small class="text-muted ms-2">₹${item.price}</small>
                            </div>

                            <input type="number"
                                   min="1"
                                   value="1"
                                   id="qty-${item.id}"
                                   class="form-control form-control-sm me-2"
                                   style="width:55px;height:30px;">

                            <button class="btn btn-sm btn-outline-primary px-2"
                                    onclick="addItem(${item.id})">
                                Add
                            </button>
                        </div>
                    `;
                });
            }
        });
}

/* ================= ADD ITEM ================= */

function addItem(menuId) {
    const qty = parseInt(document.getElementById(`qty-${menuId}`).value);

    const existing = selectedItems.find(i => i.menu === menuId);

    if (existing) {
        existing.quantity += qty;
    } else {
        selectedItems.push({ menu: menuId, quantity: qty });
    }

    renderOrderItems();
}

/* ================= RENDER ORDER ================= */

function renderOrderItems() {
    const list = document.getElementById('orderItems');
    list.innerHTML = "";

    selectedItems.forEach(item => {
        list.innerHTML += `
            <li class="list-group-item py-1 px-2 d-flex justify-content-between"
                style="max-width:420px;">
                <span>Menu ${item.menu}</span>
                <span class="badge bg-secondary">× ${item.quantity}</span>
            </li>
        `;
    });
}

/* ================= PLACE ORDER ================= */

function placeOrder() {
    const tableId = document.getElementById('tableSelect').value;

    if (!tableId) {
        alert("Please select a table");
        return;
    }

    if (selectedItems.length === 0) {
        alert("Please add menu items");
        return;
    }

    fetch('/api/order/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCookie('csrftoken')
        },
        body: JSON.stringify({
            table: tableId,
            items: selectedItems
        })
    })
    .then(res => res.json())
    .then(() => {
        alert("✅ Order placed");
        location.reload();
    });
}

/* ================= CSRF ================= */

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie) {
        document.cookie.split(';').forEach(cookie => {
            cookie = cookie.trim();
            if (cookie.startsWith(name + '=')) {
                cookieValue = decodeURIComponent(cookie.slice(name.length + 1));
            }
        });
    }
    return cookieValue;
}
