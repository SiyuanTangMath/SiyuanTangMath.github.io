// Load before MathJax. The HTML already contains readable formulas as a fallback.
window.MathJax = {
    options: { enableMenu: false },
    startup: {
        typeset: false,
        async pageReady() {
            const math = window.MathJax;
            await math.startup.defaultPageReady();
            // Standalone conversion skips page typesetting. Install the SVG styles
            // before insertion so assistive MathML does not appear as a second formula.
            document.head.appendChild(math.svgStylesheet());
            for (const formula of document.querySelectorAll('.paper-abstract [data-tex]')) {
                try {
                    const metrics = math.getMetricsFor(formula, false);
                    const output = await math.tex2svgPromise(formula.dataset.tex, { ...metrics, display: false });
                    if (output.querySelector('svg') && !output.querySelector('[data-mml-node="merror"]')) {
                        formula.replaceChildren(output);
                    }
                } catch (error) {
                    console.warn('Could not typeset an abstract formula:', error);
                }
            }
        }
    }
};
