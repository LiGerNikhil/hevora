/**
 * Hevora.tech - Animation & Interaction System
 * Parallax, 3D effects, scroll animations
 */

(function() {
    'use strict';

    // ========================================
    // Configuration
    // ========================================
    const config = {
        parallaxElements: '.parallax-layer',
        revealElements: '.reveal, .reveal-left, .reveal-right, .reveal-scale',
        navbar: '#navbar',
        mobileToggle: '#navbar-toggle',
        mobileMenu: '.mobile-menu',
        card3d: '.card-3d',
        scrollThreshold: 50,
        parallaxSmoothness: 0.1,
        prefersReducedMotion: window.matchMedia('(prefers-reduced-motion: reduce)').matches
    };

    // ========================================
    // Utility Functions
    // ========================================
    const utils = {
        throttle: (func, limit) => {
            let inThrottle;
            return function(...args) {
                if (!inThrottle) {
                    func.apply(this, args);
                    inThrottle = true;
                    setTimeout(() => inThrottle = false, limit);
                }
            };
        },

        debounce: (func, wait) => {
            let timeout;
            return function(...args) {
                clearTimeout(timeout);
                timeout = setTimeout(() => func.apply(this, args), wait);
            };
        },

        lerp: (start, end, factor) => start + (end - start) * factor,

        clamp: (value, min, max) => Math.min(Math.max(value, min), max),

        isInViewport: (element, threshold = 0) => {
            const rect = element.getBoundingClientRect();
            return (
                rect.top < window.innerHeight + threshold &&
                rect.bottom > -threshold
            );
        }
    };

    // ========================================
    // Navbar Module
    // ========================================
    const navbar = {
        element: null,
        isScrolled: false,

        init() {
            this.element = document.querySelector(config.navbar);
            if (!this.element) return;

            this.bindEvents();
            this.checkScroll();
        },

        bindEvents() {
            window.addEventListener('scroll', utils.throttle(() => {
                this.checkScroll();
            }, 100), { passive: true });
        },

        checkScroll() {
            const shouldBeScrolled = window.scrollY > config.scrollThreshold;
            if (shouldBeScrolled !== this.isScrolled) {
                this.isScrolled = shouldBeScrolled;
                this.element.classList.toggle('scrolled', this.isScrolled);
            }
        }
    };

    // ========================================
    // Mobile Menu Module
    // ========================================
    const mobileMenu = {
        toggle: null,
        menu: null,
        isOpen: false,

        init() {
            this.toggle = document.querySelector(config.mobileToggle);
            if (!this.toggle) return;

            this.createMenu();
            this.bindEvents();
        },

        createMenu() {
            const navLinks = document.querySelector('#navbar-links');
            if (!navLinks) return;

            this.menu = document.createElement('div');
            this.menu.className = 'mobile-menu';
            this.menu.innerHTML = navLinks.innerHTML;
            document.body.appendChild(this.menu);
        },

        bindEvents() {
            this.toggle.addEventListener('click', () => this.toggleMenu());

            this.menu?.querySelectorAll('a').forEach(link => {
                link.addEventListener('click', () => this.closeMenu());
            });

            document.addEventListener('keydown', (e) => {
                if (e.key === 'Escape' && this.isOpen) {
                    this.closeMenu();
                }
            });
        },

        toggleMenu() {
            this.isOpen = !this.isOpen;
            this.menu.classList.toggle('active', this.isOpen);
            document.body.style.overflow = this.isOpen ? 'hidden' : '';
            
            const spans = this.toggle.querySelectorAll('span');
            if (this.isOpen) {
                spans[0].style.transform = 'rotate(45deg) translate(5px, 5px)';
                spans[1].style.transform = 'rotate(-45deg) translate(5px, -5px)';
            } else {
                spans[0].style.transform = '';
                spans[1].style.transform = '';
            }
        },

        closeMenu() {
            this.isOpen = false;
            this.menu.classList.remove('active');
            document.body.style.overflow = '';
            
            const spans = this.toggle.querySelectorAll('span');
            spans[0].style.transform = '';
            spans[1].style.transform = '';
        }
    };

    // ========================================
    // Reveal on Scroll Module
    // ========================================
    const revealOnScroll = {
        elements: [],
        observer: null,

        init() {
            this.elements = document.querySelectorAll(config.revealElements);
            if (!this.elements.length || config.prefersReducedMotion) {
                this.elements.forEach(el => el.classList.add('active'));
                return;
            }

            this.createObserver();
            this.elements.forEach(el => this.observer.observe(el));
        },

        createObserver() {
            const options = {
                root: null,
                rootMargin: '0px 0px -10% 0px',
                threshold: 0.1
            };

            this.observer = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('active');
                        this.observer.unobserve(entry.target);
                    }
                });
            }, options);
        }
    };

    // ========================================
    // Parallax Module
    // ========================================
    const parallax = {
        elements: [],
        scrollY: 0,
        ticking: false,

        init() {
            if (config.prefersReducedMotion) return;

            this.elements = document.querySelectorAll(config.parallaxElements);
            if (!this.elements.length) return;

            this.elements.forEach(el => {
                el._parallaxSpeed = parseFloat(el.dataset.speed) || 0.5;
                el._currentY = 0;
                el._targetY = 0;
            });

            this.bindEvents();
            this.animate();
        },

        bindEvents() {
            window.addEventListener('scroll', () => {
                this.scrollY = window.scrollY;
                if (!this.ticking) {
                    requestAnimationFrame(() => this.animate());
                    this.ticking = true;
                }
            }, { passive: true });
        },

        animate() {
            this.elements.forEach(el => {
                const rect = el.getBoundingClientRect();
                const windowHeight = window.innerHeight;
                
                if (rect.top < windowHeight && rect.bottom > 0) {
                    const scrollProgress = (windowHeight - rect.top) / (windowHeight + rect.height);
                    el._targetY = scrollProgress * 100 * el._parallaxSpeed;
                    
                    el._currentY = utils.lerp(el._currentY, el._targetY, config.parallaxSmoothness);
                    el.style.transform = `translate3d(0, ${el._currentY}px, 0)`;
                }
            });

            this.ticking = false;
        }
    };

    // ========================================
    // 3D Card Effect Module
    // ========================================
    const card3d = {
        cards: [],

        init() {
            if (config.prefersReducedMotion || window.matchMedia('(pointer: coarse)').matches) {
                return;
            }

            this.cards = document.querySelectorAll(config.card3d);
            this.cards.forEach(card => {
                this.bindCardEvents(card);
            });
        },

        bindCardEvents(card) {
            let rafId = null;
            let currentRotateX = 0;
            let currentRotateY = 0;

            card.addEventListener('mousemove', (e) => {
                if (rafId) return;

                rafId = requestAnimationFrame(() => {
                    const rect = card.getBoundingClientRect();
                    const x = e.clientX - rect.left;
                    const y = e.clientY - rect.top;
                    const centerX = rect.width / 2;
                    const centerY = rect.height / 2;

                    const rotateX = ((y - centerY) / centerY) * -10;
                    const rotateY = ((x - centerX) / centerX) * 10;

                    currentRotateX = utils.lerp(currentRotateX, rotateX, 0.1);
                    currentRotateY = utils.lerp(currentRotateY, rotateY, 0.1);

                    card.style.transform = `
                        perspective(1000px)
                        rotateX(${currentRotateX}deg)
                        rotateY(${currentRotateY}deg)
                        translateZ(20px)
                    `;

                    rafId = null;
                });
            });

            card.addEventListener('mouseleave', () => {
                card.style.transform = 'perspective(1000px) rotateX(0) rotateY(0) translateZ(0)';
                currentRotateX = 0;
                currentRotateY = 0;
            });
        }
    };

    // ========================================
    // Smooth Scroll Module
    // ========================================
    const smoothScroll = {
        init() {
            document.querySelectorAll('a[href^="#"]').forEach(anchor => {
                anchor.addEventListener('click', (e) => {
                    const href = anchor.getAttribute('href');
                    if (href === '#') return;

                    const target = document.querySelector(href);
                    if (target) {
                        e.preventDefault();
                        target.scrollIntoView({
                            behavior: config.prefersReducedMotion ? 'auto' : 'smooth',
                            block: 'start'
                        });
                    }
                });
            });
        }
    };

    // ========================================
    // Magnetic Button Effect
    // ========================================
    const magneticButtons = {
        buttons: [],

        init() {
            if (config.prefersReducedMotion || window.matchMedia('(pointer: coarse)').matches) {
                return;
            }

            this.buttons = document.querySelectorAll('.btn-magnetic');
            this.buttons.forEach(btn => this.bindButton(btn));
        },

        bindButton(btn) {
            btn.addEventListener('mousemove', (e) => {
                const rect = btn.getBoundingClientRect();
                const x = e.clientX - rect.left - rect.width / 2;
                const y = e.clientY - rect.top - rect.height / 2;

                btn.style.transform = `translate(${x * 0.3}px, ${y * 0.3}px)`;
            });

            btn.addEventListener('mouseleave', () => {
                btn.style.transform = '';
            });
        }
    };

    // ========================================
    // Text Scramble Effect
    // ========================================
    const textScramble = {
        chars: '!<>-_\\/[]{}—=+*^?#________',
        
        init() {
            document.querySelectorAll('[data-scramble]').forEach(el => {
                this.bindElement(el);
            });
        },

        bindElement(el) {
            const originalText = el.textContent;
            let frame = 0;
            let queue = [];

            el.addEventListener('mouseenter', () => {
                queue = [];
                for (let i = 0; i < originalText.length; i++) {
                    queue.push({
                        from: this.chars[Math.floor(Math.random() * this.chars.length)],
                        to: originalText[i],
                        start: Math.floor(Math.random() * 40),
                        end: Math.floor(Math.random() * 40) + 40
                    });
                }
                frame = 0;
                this.animate(el, queue, frame, originalText);
            });
        },

        animate(el, queue, frame, originalText) {
            let output = '';
            let complete = 0;

            for (let i = 0; i < queue.length; i++) {
                let { from, to, start, end } = queue[i];
                let char = queue[i].char;

                if (frame >= end) {
                    complete++;
                    output += to;
                } else if (frame >= start) {
                    if (!char || Math.random() < 0.28) {
                        char = this.chars[Math.floor(Math.random() * this.chars.length)];
                        queue[i].char = char;
                    }
                    output += char;
                } else {
                    output += from;
                }
            }

            el.textContent = output;

            if (complete < queue.length) {
                requestAnimationFrame(() => this.animate(el, queue, frame + 1, originalText));
            } else {
                el.textContent = originalText;
            }
        }
    };

    // ========================================
    // Counter Animation
    // ========================================
    const counters = {
        elements: [],

        init() {
            this.elements = document.querySelectorAll('[data-counter]');
            if (!this.elements.length) return;

            const observer = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        this.animate(entry.target);
                        observer.unobserve(entry.target);
                    }
                });
            }, { threshold: 0.5 });

            this.elements.forEach(el => observer.observe(el));
        },

        animate(el) {
            const target = parseInt(el.dataset.counter);
            const duration = parseInt(el.dataset.duration) || 2000;
            const suffix = el.dataset.suffix || '';
            const prefix = el.dataset.prefix || '';
            
            let start = 0;
            const startTime = performance.now();

            const step = (currentTime) => {
                const elapsed = currentTime - startTime;
                const progress = Math.min(elapsed / duration, 1);
                
                // Ease out cubic
                const easeProgress = 1 - Math.pow(1 - progress, 3);
                const current = Math.floor(easeProgress * target);
                
                el.textContent = prefix + current.toLocaleString() + suffix;

                if (progress < 1) {
                    requestAnimationFrame(step);
                } else {
                    el.textContent = prefix + target.toLocaleString() + suffix;
                }
            };

            requestAnimationFrame(step);
        }
    };

    // ========================================
    // Initialize All Modules
    // ========================================
    document.addEventListener('DOMContentLoaded', () => {
        navbar.init();
        mobileMenu.init();
        revealOnScroll.init();
        parallax.init();
        card3d.init();
        smoothScroll.init();
        magneticButtons.init();
        textScramble.init();
        counters.init();

        // Add loaded class to body
        document.body.classList.add('loaded');
    });

    // Re-initialize on Turbo/HTMX load
    document.addEventListener('turbo:load', () => {
        navbar.init();
        mobileMenu.init();
        revealOnScroll.init();
        parallax.init();
        card3d.init();
        smoothScroll.init();
        magneticButtons.init();
        textScramble.init();
        counters.init();
    });

})();
