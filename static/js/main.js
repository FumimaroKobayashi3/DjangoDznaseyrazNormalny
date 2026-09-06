// matches/static/js/main.js

function deleteItem(url) {
    if (confirm("Точно удалить?")) {
        // Получаем CSRF-токен из кук Django
        let csrftoken = document.cookie.split('; ')
            .find(row => row.startsWith('csrftoken='))
            ?.split('=')[1];

        fetch(url, {
            method: 'POST',
            headers: {
                'X-CSRFToken': csrftoken,
                'Content-Type': 'application/json'
            }
        }).then(response => {
            if (response.ok) {
                window.location.reload();
            } else {
                alert("Ошибка удаления");
            }
        });
    }
}