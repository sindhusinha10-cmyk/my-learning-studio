/**
 * One builder for every "Open Allure HTML" link.
 *
 * GET /api/reports/html (step0/server.py) resolves in this order:
 *
 *   1. ?subject=<slug>&step=<step>  -> runtime/reports/subjects/<slug>/<step>/latest.html
 *   2. ?id=<report id>              -> that exact report, run wide or subject scoped
 *   3. ?step=<step>                 -> runtime/reports/latest_<step>.html, which is the
 *                                      last run of ANY subject
 *
 * Two consequences this helper exists to prevent:
 *
 *  - A bare ?step= link answers with another subject's latest report as soon as more
 *    than one subject has run, so a Step view must pass its selected subject.
 *  - The subject branch is checked before the id branch, so a link that carries both
 *    an id and a subject shows the subject's newest report instead of the selected
 *    one. Open one exact report with id (plus step), never with subject.
 *
 * A report that has not run is answered with a 200 "not run yet" page, not a 404, so
 * a link that loads is still not proof that the report exists.
 *
 * No en dash or em dash is used in this file.
 */

export function reportHref({ id, step, subject } = {}) {
  const params = new URLSearchParams();
  if (id) params.set('id', String(id));
  if (step) params.set('step', String(step));
  if (subject) params.set('subject', String(subject));
  const query = params.toString();
  return '/api/reports/html' + (query ? '?' + query : '');
}

/**
 * Link for one step of the selected subject. Without a subject it still opens a
 * page rather than a broken link, but the page it opens is the last run of any
 * subject, so callers should always pass the selection.
 */
export function stepReportHref(step, subject) {
  return reportHref({ step, subject });
}
