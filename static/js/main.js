/**
 * CodePro Association — Main JavaScript v2
 * Features: progress bar, scroll-reveal (multi-direction),
 *           stat counter, parallax shapes, active nav
 */
document.addEventListener('DOMContentLoaded', function () {

    // =========================================
    // 1. Scroll Progress Bar
    // =========================================
    const progressBar = document.querySelector('.cpro-progress-bar');
    if (progressBar) {
        window.addEventListener('scroll', function () {
            const h = document.documentElement;
            const pct = (h.scrollTop / (h.scrollHeight - h.clientHeight)) * 100;
            progressBar.style.width = pct + '%';
        }, { passive: true });
    }

    // =========================================
    // 2. Navbar scroll effect
    // =========================================
    const navbar = document.getElementById('mainNavbar');
    if (navbar) {
        window.addEventListener('scroll', function () {
            navbar.classList.toggle('scrolled', window.scrollY > 50);
        }, { passive: true });
    }

    // =========================================
    // 3. Scroll Reveal (Intersection Observer)
    //    Supports: .anim-fade-up, .anim-fade-left,
    //              .anim-fade-right, .anim-scale-in
    // =========================================
    const animSelectors = '.anim-fade-up, .anim-fade-left, .anim-fade-right, .anim-scale-in';
    const animElements = document.querySelectorAll(animSelectors);

    if (animElements.length > 0 && 'IntersectionObserver' in window) {
        const revealObserver = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    entry.target.classList.add('in-view');
                    revealObserver.unobserve(entry.target);
                }
            });
        }, {
            threshold: 0.12,
            rootMargin: '0px 0px -50px 0px'
        });

        animElements.forEach(function (el) {
            revealObserver.observe(el);
        });
    } else {
        animElements.forEach(function (el) {
            el.classList.add('in-view');
        });
    }

    // =========================================
    // 4. Stat Counter Animation
    // =========================================
    const statNumbers = document.querySelectorAll('[data-count-to]');
    if (statNumbers.length > 0 && 'IntersectionObserver' in window) {
        const counterObserver = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    animateCounter(entry.target);
                    counterObserver.unobserve(entry.target);
                }
            });
        }, { threshold: 0.5 });

        statNumbers.forEach(function (el) {
            counterObserver.observe(el);
        });
    }

    function animateCounter(el) {
        const target = parseInt(el.getAttribute('data-count-to'), 10);
        const suffix = el.getAttribute('data-count-suffix') || '';
        const duration = 1800;
        const start = performance.now();

        function update(now) {

            const elapsed = now - start;
            const progress = Math.min(elapsed / duration, 1);
            // ease-out cubic
            const eased = 1 - Math.pow(1 - progress, 3);
            const current = Math.round(eased * target);

            el.textContent = current.toLocaleString() + suffix;

            if (progress < 1) {
                requestAnimationFrame(update);
            }
        }
        requestAnimationFrame(update);
    }

    // =========================================
    // 5. Parallax Shapes on Scroll
    // =========================================
    const parallaxShapes = document.querySelectorAll('[data-parallax-speed]');
    if (parallaxShapes.length > 0) {
        let ticking = false;
        window.addEventListener('scroll', function () {
            if (!ticking) {
                requestAnimationFrame(function () {
                    const scrollY = window.scrollY;
                    parallaxShapes.forEach(function (shape) {
                        const speed = parseFloat(shape.getAttribute('data-parallax-speed')) || 0.2;
                        const yOffset = scrollY * speed * 0.15;
                        shape.style.transform = 'translateY(' + (-yOffset) + 'px)';
                    });
                    ticking = false;
                });
                ticking = true;
            }
        }, { passive: true });
    }

    // =========================================
    // 6. Active nav link highlight
    // =========================================
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.cpro-navbar .nav-link');
    navLinks.forEach(function (link) {
        const href = link.getAttribute('href');
        if (href && href !== '/' && currentPath.startsWith(href)) {
            link.classList.add('active');
        } else if (href === '/' && currentPath === '/') {
            link.classList.add('active');
        }
    });

    // =========================================
    // 7. Smooth scroll for anchor links
    // =========================================
    document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
        anchor.addEventListener('click', function (e) {
            const targetId = this.getAttribute('href').substring(1);
            const target = document.getElementById(targetId);
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // =========================================
    // 8. Back to Top Button
    // =========================================
    const backToTopBtn = document.getElementById('backToTop');
    if (backToTopBtn) {
        window.addEventListener('scroll', function () {
            if (window.scrollY > 400) {
                backToTopBtn.classList.add('visible');
            } else {
                backToTopBtn.classList.remove('visible');
            }
        }, { passive: true });

        backToTopBtn.addEventListener('click', function (e) {
            e.preventDefault();
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });
    }

    // =========================================
    // 9. Owl Carousel (if loaded)
    // =========================================
    if (typeof jQuery !== 'undefined' && jQuery.fn.owlCarousel) {
        jQuery('.owl-carousel.cpro-events-carousel').owlCarousel({
            loop: true, margin: 24, nav: true,
            navText: [
                '<span class="material-icons-round">chevron_left</span>',
                '<span class="material-icons-round">chevron_right</span>'
            ],
            dots: true, autoplay: true, autoplayTimeout: 5000,
            autoplayHoverPause: true,
            responsive: { 0: { items: 1 }, 768: { items: 2 }, 1200: { items: 3 } }
        });
    }

});
