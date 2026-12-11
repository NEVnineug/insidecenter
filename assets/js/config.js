/* Site configuration — edit without touching main.js.
 * formEndpoint: where booking requests are POSTed (JSON).
 *   Default: FormSubmit (https://formsubmit.co) delivering to the clinic's e-mail.
 *   The FIRST submission sends an activation e-mail to inside.center.lviv@gmail.com —
 *   click "Activate" in it once, after which all requests arrive as e-mails.
 *   Can be replaced with any JSON endpoint (Formspree, Google Apps Script, CRM webhook, Telegram bot proxy).
 * If sending fails, the visitor sees a fallback: call button + pre-filled e-mail link, so no lead is lost silently.
 */
window.INSIDE_CONFIG = {
  formEndpoint: 'https://formsubmit.co/ajax/inside.center.lviv@gmail.com'
};
