document.addEventListener('DOMContentLoaded', () => {
    const menuToggle = document.getElementById('menuToggle');
    const menuClose = document.getElementById('menuClose');
    const sideDrawer = document.getElementById('sideDrawer');
    const drawerBackdrop = document.getElementById('drawerBackdrop');
    const navLinks = document.querySelectorAll('.drawer-nav a');

    // Открытие и закрытие бокового меню
    function openDrawer() {
        sideDrawer.classList.add('open');
        drawerBackdrop.classList.add('visible');
    }

    function closeDrawer() {
        sideDrawer.classList.remove('open');
        drawerBackdrop.classList.remove('visible');
    }

    menuToggle.addEventListener('click', openDrawer);
    menuClose.addEventListener('click', closeDrawer);
    drawerBackdrop.addEventListener('click', closeDrawer);

    // Закрытие по клавише Escape
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && sideDrawer.classList.contains('open')) {
            closeDrawer();
        }
    });

    // Закрывать меню при клике на пункт навигации
    navLinks.forEach(link => {
        link.addEventListener('click', closeDrawer);
    });

    // Переключение вкладок Вход / Регистрация
    const tabButtons = document.querySelectorAll('.tab-btn');
    const authForms = document.querySelectorAll('.auth-form');

    tabButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            tabButtons.forEach(b => b.classList.remove('active'));
            authForms.forEach(f => f.classList.remove('active'));

            btn.classList.add('active');
            const targetForm = document.getElementById(btn.dataset.target);
            if (targetForm) {
                targetForm.classList.add('active');
            }
        });
    });
});
