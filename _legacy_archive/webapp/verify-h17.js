const fs = require('fs');
const content = fs.readFileSync('history/book/src/17-great-revolt-1857.html', 'utf-8');

// Check for em-dash (U+2014) and en-dash (U+2013)
const emDashCount = (content.match(/—/g) || []).length;
const enDashCount = (content.match(/–/g) || []).length;
console.log('Em-dashes (U+2014):', emDashCount);
console.log('En-dashes (U+2013):', enDashCount);

// Check for accessibility attributes
const roleImgCount = (content.match(/role="img"/g) || []).length;
const ariaLabelledbyCount = (content.match(/aria-labelledby=/g) || []).length;
const srOnlyCount = (content.match(/sr-only/g) || []).length;
const accessibleTwinCount = (content.match(/accessible-twin/g) || []).length;
const titleCount = (content.match(/<title id=/g) || []).length;
const descCount = (content.match(/<desc id=/g) || []).length;

console.log('role="img":', roleImgCount);
console.log('aria-labelledby:', ariaLabelledbyCount);
console.log('sr-only:', srOnlyCount);
console.log('accessible-twin:', accessibleTwinCount);
console.log('<title id=:', titleCount);
console.log('<desc id=:', descCount);

// Check print CSS
const printMediaCount = (content.match(/@media print/g) || []).length;
const breakInsideAvoidCount = (content.match(/page-break-inside:\s*avoid/g) || []).length;
const breakInsideAutoCount = (content.match(/page-break-inside:\s*auto/g) || []).length;
console.log('@media print:', printMediaCount);
console.log('page-break-inside: avoid:', breakInsideAvoidCount);
console.log('page-break-inside: auto:', breakInsideAutoCount);

// Check stroke-width >= 1.5px
const strokeWidthMatches = content.match(/stroke-width="([\d.]+)"/g);
console.log('stroke-width attributes:', strokeWidthMatches);
if (strokeWidthMatches) {
  strokeWidthMatches.forEach(m => {
    const val = parseFloat(m.match(/[\d.]+/)[0]);
    if (val < 1.5) console.log('  WARNING: stroke-width < 1.5px:', m);
  });
}

// Check figure break-inside:avoid
const figureCount = (content.match(/<figure/g) || []).length;
console.log('<figure> elements:', figureCount);

// Check for table break-inside:avoid
const tableCount = (content.match(/<table/g) || []).length;
console.log('<table> elements:', tableCount);

// Check for SVG wrap with page-break-inside:avoid
const svgWrapCount = (content.match(/class="svg-wrap"/g) || []).length;
console.log('.svg-wrap elements:', svgWrapCount);