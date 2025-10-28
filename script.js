// ===================================
// Medical Appointment Chatbot JavaScript
// Built by Tech Titans Team
// ===================================

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    initNavigation();
    initScrollEffects();
    initAnimations();
    initContactForm();
    initDemo();
});

// ===================================
// Navigation Functions
// ===================================
function initNavigation() {
    const navLinks = document.querySelectorAll('.nav-link');
    const footerLinks = document.querySelectorAll('.footer-link');
    const hamburger = document.getElementById('hamburger');
    const navMenu = document.getElementById('nav-menu');
    
    // Smooth scrolling for navigation links
    function smoothScroll(e) {
        e.preventDefault();
        const targetId = this.getAttribute('href');
        const targetSection = document.querySelector(targetId);
        
        if (targetSection) {
            const header = document.querySelector('.header');
            const headerHeight = header ? header.offsetHeight : 0;
            const targetPosition = targetSection.offsetTop - headerHeight;
            
            window.scrollTo({
                top: targetPosition,
                behavior: 'smooth'
            });
            
            // Close mobile menu if open
            if (navMenu && navMenu.classList.contains('active')) {
                navMenu.classList.remove('active');
                hamburger.classList.remove('active');
            }
        }
    }
    
    navLinks.forEach(link => link.addEventListener('click', smoothScroll));
    footerLinks.forEach(link => link.addEventListener('click', smoothScroll));
    
    // Mobile menu toggle
    if (hamburger && navMenu) {
        hamburger.addEventListener('click', function(e) {
            e.stopPropagation();
            hamburger.classList.toggle('active');
            navMenu.classList.toggle('active');
        });
        
        // Close mobile menu when clicking outside
        document.addEventListener('click', function(e) {
            if (!hamburger.contains(e.target) && !navMenu.contains(e.target)) {
                hamburger.classList.remove('active');
                navMenu.classList.remove('active');
            }
        });
    }
}

// ===================================
// Scroll Effects
// ===================================
function initScrollEffects() {
    const header = document.getElementById('header');
    let lastScroll = 0;
    
    window.addEventListener('scroll', function() {
        const currentScroll = window.pageYOffset;
        
        // Add shadow to header when scrolled
        if (header) {
            if (currentScroll > 50) {
                header.classList.add('scrolled');
            } else {
                header.classList.remove('scrolled');
            }
        }
        
        lastScroll = currentScroll;
    });
}

// ===================================
// Scroll Animations (AOS-like)
// ===================================
function initAnimations() {
    const observerOptions = {
        threshold: 0.15,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('aos-animate');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);
    
    // Observe all elements with data-aos attribute
    const animatedElements = document.querySelectorAll('[data-aos]');
    animatedElements.forEach(element => {
        observer.observe(element);
    });
}

// ===================================
// Contact Form Handling
// ===================================
function initContactForm() {
    const contactForm = document.getElementById('contactForm');
    const formSuccess = document.getElementById('formSuccess');
    
    if (contactForm) {
        contactForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            // Get form data
            const formData = new FormData(contactForm);
            const data = {
                name: formData.get('name'),
                email: formData.get('email'),
                subject: formData.get('subject'),
                message: formData.get('message')
            };
            
            // Simulate form submission (in production, send to backend)
            console.log('Form submitted:', data);
            
            // Show success message
            if (formSuccess) {
                formSuccess.classList.add('show');
                contactForm.reset();
                
                // Hide success message after 5 seconds
                setTimeout(function() {
                    formSuccess.classList.remove('show');
                }, 5000);
            }
            
            // In production, you would send this to your Flask backend:
            // fetch('/api/contact', {
            //     method: 'POST',
            //     headers: {
            //         'Content-Type': 'application/json'
            //     },
            //     body: JSON.stringify(data)
            // })
            // .then(response => response.json())
            // .then(result => {
            //     console.log('Success:', result);
            //     formSuccess.classList.add('show');
            //     contactForm.reset();
            // })
            // .catch(error => {
            //     console.error('Error:', error);
            //     alert('There was an error submitting your message. Please try again.');
            // });
        });
    }
}

// ===================================
// Demo Chatbot Functionality
// ===================================
function initDemo() {
    // This function would initialize the actual chatbot demo
    // In production, this would connect to your Flask backend
    console.log('Demo chatbot initialized');
}

function openDemo() {
    // Open demo chatbot in modal or new page
    alert('Demo chatbot would open here!\n\nIn the full version, this would:\n- Open a modal with the chatbot interface\n- Connect to Dialogflow via your Flask backend\n- Allow real-time conversation\n- Show appointment booking flow');
    
    // In production, you would:
    // 1. Open a modal with chatbot interface
    // 2. Initialize WebSocket connection to Flask backend
    // 3. Send messages to Dialogflow through Flask
    // 4. Handle responses and update UI
    
    // Example modal code:
    // const modal = document.createElement('div');
    // modal.className = 'chatbot-modal';
    // modal.innerHTML = `
    //     <div class="chatbot-container">
    //         <div class="chatbot-header">
    //             <h3>MediBot Assistant</h3>
    //             <button onclick="closeDemo()">×</button>
    //         </div>
    //         <div class="chatbot-messages" id="chatMessages"></div>
    //         <div class="chatbot-input">
    //             <input type="text" id="userInput" placeholder="Type your message...">
    //             <button onclick="sendMessage()">Send</button>
    //         </div>
    //     </div>
    // `;
    // document.body.appendChild(modal);
}

function scrollToSection(sectionId) {
    const section = document.getElementById(sectionId);
    if (section) {
        const header = document.querySelector('.header');
        const headerHeight = header ? header.offsetHeight : 0;
        const targetPosition = section.offsetTop - headerHeight;
        
        window.scrollTo({
            top: targetPosition,
            behavior: 'smooth'
        });
    }
}

// ===================================
// Chatbot Integration Functions
// (For production use with Flask backend)
// ===================================

// WebSocket connection for real-time chat
let socket;

function initWebSocket() {
    // In production, connect to Flask-SocketIO
    // socket = io.connect('http://localhost:5000');
    
    // socket.on('connect', function() {
    //     console.log('Connected to chatbot server');
    // });
    
    // socket.on('bot_response', function(data) {
    //     displayBotMessage(data.message);
    // });
}

function sendMessage() {
    const input = document.getElementById('userInput');
    if (!input) return;
    
    const message = input.value.trim();
    if (message === '') return;
    
    // Display user message
    displayUserMessage(message);
    
    // In production, send to Flask backend via WebSocket
    // socket.emit('send_message', {
    //     message: message,
    //     session_id: getSessionId()
    // });
    
    // Or via REST API:
    // fetch('/api/chat', {
    //     method: 'POST',
    //     headers: {
    //         'Content-Type': 'application/json'
    //     },
    //     body: JSON.stringify({
    //         message: message,
    //         session_id: getSessionId()
    //     })
    // })
    // .then(response => response.json())
    // .then(data => {
    //     displayBotMessage(data.response);
    // })
    // .catch(error => {
    //     console.error('Error:', error);
    // });
    
    input.value = '';
}

function displayUserMessage(message) {
    const messagesContainer = document.getElementById('chatMessages');
    if (!messagesContainer) return;
    
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message user-message';
    messageDiv.textContent = message;
    messagesContainer.appendChild(messageDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function displayBotMessage(message) {
    const messagesContainer = document.getElementById('chatMessages');
    if (!messagesContainer) return;
    
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message bot-message';
    messageDiv.textContent = message;
    messagesContainer.appendChild(messageDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function getSessionId() {
    // Generate or retrieve session ID
    let sessionId = sessionStorage.getItem('chatbot_session_id');
    if (!sessionId) {
        sessionId = 'session_' + Date.now() + '_' + Math.random().toString(36).substr(2, 9);
        sessionStorage.setItem('chatbot_session_id', sessionId);
    }
    return sessionId;
}

// ===================================
// Utility Functions
// ===================================

// Debounce function for performance optimization
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Format date for display
function formatDate(date) {
    const options = { year: 'numeric', month: 'long', day: 'numeric' };
    return new Date(date).toLocaleDateString('en-US', options);
}

// Format time for display
function formatTime(time) {
    const [hours, minutes] = time.split(':');
    const hour = parseInt(hours);
    const ampm = hour >= 12 ? 'PM' : 'AM';
    const displayHour = hour % 12 || 12;
    return `${displayHour}:${minutes} ${ampm}`;
}

// Validate email
function isValidEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

// Show notification
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.classList.add('show');
    }, 100);
    
    setTimeout(() => {
        notification.classList.remove('show');
        setTimeout(() => {
            document.body.removeChild(notification);
        }, 300);
    }, 3000);
}

// ===================================
// Export functions for global use
// ===================================
window.openDemo = openDemo;
window.scrollToSection = scrollToSection;
window.sendMessage = sendMessage;

console.log('Medical Appointment Chatbot - Ready! 🏥');
console.log('Built by Tech Titans Team with Dialogflow & Google Sheets');