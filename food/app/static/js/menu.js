document.addEventListener("DOMContentLoaded", loadMenus);

// 🔹 Load menu list
function loadMenus() {
    fetch('/api/menu/')
        .then(res => res.json())
        .then(data => renderMenus(data));
}

// 🔹 Render menu table
function renderMenus(menus) {
    const tbody = document.getElementById('menuBody');
    tbody.innerHTML = '';

    menus.forEach(menu => {
        tbody.innerHTML += `
            <tr>
                <td>${menu.id}</td>
                <td>${menu.name}</td>
                <td>${menu.category}</td>
                <td>₹${menu.price}</td>
                <td>${menu.available ? 'Yes' : 'No'}</td>
                <td>
                    <button class="btn btn-sm btn-danger" onclick="deleteMenu(${menu.id})">Delete</button>
                </td>
            </tr>
        `;
    });
}

// 🔹 Add menu item
function addMenu() {
    const name = document.getElementById('name').value;
    const category = document.getElementById('category').value;
    const price = document.getElementById('price').value;
    const available = document.getElementById('available').value === 'true';

    if (!name || !price) {
        alert("Name and Price required");
        return;
    }

    fetch('/api/menu/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCookie('csrftoken')
        },
        body: JSON.stringify({
            name,
            category,
            price,
            available
        })
    })
    .then(() => {
        loadMenus();   // refresh list
        clearForm();
    });
}

// 🔹 Delete menu item
function deleteMenu(id) {
    if (!confirm("Delete this item?")) return;

    fetch(`/api/menu/${id}/`, {
        method: 'DELETE',
        headers: {
            'X-CSRFToken': getCookie('csrftoken')
        }
    })
    .then(() => loadMenus());
}

// 🔹 Clear form
function clearForm() {
    document.getElementById('name').value = '';
    document.getElementById('price').value = '';
}

// 🔹 CSRF helper
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let cookie of cookies) {
            cookie = cookie.trim();
            if (cookie.startsWith(name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}
