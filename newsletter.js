// Newsletter signup form for the static site.
(function () {
  var ENDPOINT = 'https://vcardqrcodegenerator.com/api/v1/newsletter';
  var EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

  function showStatus(form, message, color) {
    var section = form.closest('#newsletter-signup') || form.parentNode;
    var status = section ? section.querySelector('[data-newsletter-status]') : null;
    if (!status) return;
    status.textContent = message;
    status.style.color = color || '#a5b4fc';
  }

  function handleSubmit(event) {
    event.preventDefault();
    var form = event.currentTarget;
    var input = form.querySelector('input[name="email"]');
    var button = form.querySelector('button[type="submit"]');
    var honeypot = form.querySelector('input[name="_honey"]');
    var email = input ? input.value.trim() : '';

    if (honeypot && honeypot.value) {
      showStatus(form, 'Thanks! You are on the list.', '#86efac');
      return;
    }
    if (!EMAIL_PATTERN.test(email)) {
      showStatus(form, 'Please enter a valid email address.', '#fca5a5');
      if (input) input.focus();
      return;
    }

    var sourceInput = form.querySelector('input[name="source"]');
    var source = (sourceInput && sourceInput.value) || location.pathname;
    if (button) { button.disabled = true; button.style.opacity = '0.7'; }
    showStatus(form, 'Subscribing...', '#a5b4fc');

    fetch(ENDPOINT, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body: JSON.stringify({ email: email, source: source })
    }).then(function (response) {
      return response.json().catch(function () { return {}; }).then(function (body) {
        if (!response.ok) {
          var message = body && body.error && body.error.message ? body.error.message : 'We could not save your email. Please try again.';
          throw new Error(message);
        }
        return body;
      });
    }).then(function () {
      form.reset();
      showStatus(form, 'Thanks! You are on the list.', '#86efac');
      try { localStorage.setItem('vcard_newsletter_subscribed', email); } catch (error) {}
      if (typeof window.gtag === 'function') {
        window.gtag('event', 'newsletter_signup', { source: location.pathname });
      }
    }).catch(function (error) {
      showStatus(form, (error && error.message) || 'We could not reach the server. Please try again.', '#fca5a5');
    }).then(function () {
      if (button) { button.disabled = false; button.style.opacity = '1'; }
    });
  }

  function init() {
    var forms = document.querySelectorAll('[data-newsletter-form]');
    Array.prototype.forEach.call(forms, function (form) {
      if (form.getAttribute('data-newsletter-bound') === '1') return;
      form.setAttribute('data-newsletter-bound', '1');
      form.addEventListener('submit', handleSubmit);
      var sourceInput = form.querySelector('input[name="source"]');
      if (sourceInput && !sourceInput.value) sourceInput.value = location.pathname;
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
