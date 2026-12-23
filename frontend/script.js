const nav = document.getElementById('nav');
const burger = document.querySelector('.burger');
const menus = document.querySelectorAll('.has-menu');

function setMenu(item, open) {
  item.classList.toggle('open', open);
  item.querySelector('button').setAttribute('aria-expanded', open);
}
function closeMenus(except) {
  menus.forEach(item => { if (item !== except) setMenu(item, false); });
}
function setNav(open) {
  nav.classList.toggle('show', open);
  burger.setAttribute('aria-expanded', open);
  burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  document.body.style.overflow = open ? 'hidden' : '';
  if (!open) closeMenus();
}

menus.forEach(item => item.querySelector('button').addEventListener('click', () => {
  const open = !item.classList.contains('open');
  closeMenus(item);
  setMenu(item, open);
}));
burger.addEventListener('click', () => setNav(!nav.classList.contains('show')));
document.addEventListener('click', e => { if (!e.target.closest('.navbar')) closeMenus(); });
document.addEventListener('keydown', e => {
  if (e.key !== 'Escape') return;
  const open = document.querySelector('.has-menu.open > button');
  if (open) { closeMenus(); open.focus(); }
  else if (nav.classList.contains('show')) { setNav(false); burger.focus(); }
});
matchMedia('(min-width: 992px)').addEventListener('change', () => setNav(false));

// If an image cannot load, show its description as text instead
function useFallback(img) {
  const box = document.createElement('span');
  box.className = 'fallback';
  box.textContent = img.alt;
  img.replaceWith(box);
}
document.querySelectorAll('img').forEach(img => {
  if (img.complete && !img.naturalWidth) useFallback(img);
  else img.addEventListener('error', () => useFallback(img));
});

const enquiryForm = document.getElementById("enquiryForm");

if (enquiryForm) {
    enquiryForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const status = document.getElementById("formStatus");
        const submitButton = enquiryForm.querySelector('button[type="submit"]');

        const formData = {
            name: document.getElementById("name").value.trim(),
            email: document.getElementById("email").value.trim(),
            phone: document.getElementById("phone").value.trim(),
            message: document.getElementById("message").value.trim()
        };

        submitButton.disabled = true;
        status.textContent = "Submitting...";

        try {
            const response = await fetch(
                "http://127.0.0.1:8000/api/enquiry/submit/",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify(formData)
                }
            );

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.message || "Submission failed.");
            }

            status.textContent = "Thank you! Your enquiry was submitted.";
            enquiryForm.reset();

        } catch (error) {
            status.textContent = "Error: " + error.message;
        } finally {
            submitButton.disabled = false;
        }
    });
}
