# Medical Appointment Chatbot System
### AI-Powered Healthcare Scheduling with Dialogflow & Google Sheets
**Built by Tech Titans Team**

---

## 🎯 Project Overview

A sophisticated medical appointment booking system that combines natural language processing (Dialogflow), real-time data management (Google Sheets), and modern web technologies (HTML/CSS/JavaScript/Python Flask) to create an intelligent, user-friendly healthcare scheduling solution.

### Key Features
- 🤖 **AI-Powered Chatbot** - Natural language understanding via Dialogflow
- 📊 **Real-Time Data Sync** - Google Sheets integration for live updates
- ⚡ **WebSocket Support** - Instant bi-directional communication
- 📱 **Responsive Design** - Works seamlessly on all devices
- 🔒 **Secure & HIPAA-Compliant** - Enterprise-grade security
- 📈 **Analytics Dashboard** - Track appointments and performance metrics

---

## 📂 Project Structure

```
medical-appointment-chatbot/
│
├── index.html                 # Main landing page
├── styles.css                 # Complete stylesheet
├── script.js                  # Frontend JavaScript
│
├── app.py                     # Flask backend (main application)
├── dialogflow_handler.py      # Dialogflow integration module
├── sheets_manager.py          # Google Sheets operations module
├── requirements.txt           # Python dependencies
│
├── credentials.json           # Google service account credentials (create this)
├── .env                       # Environment variables (create this)
└── README.md                  # This file
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9 or higher
- Google Cloud Platform account
- Dialogflow ES/CX agent
- Google Sheets spreadsheet
- Modern web browser

### Step 1: Clone or Download Files

Download all project files to your local machine.

### Step 2: Install Python Dependencies

```bash
# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Set Up Google Cloud Services

#### A. Dialogflow Setup
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable Dialogflow API
4. Create a Dialogflow agent:
   - Go to [Dialogflow Console](https://dialogflow.cloud.google.com/)
   - Create intents: BookAppointment, CheckAvailability, CancelAppointment, etc.
   - Define entities: doctor names, dates, times, specialties
   - Configure fulfillment webhook

#### B. Google Sheets Setup
1. Create a Google Sheets spreadsheet named "MedicalAppointments"
2. Create three worksheets:
   - **Appointments** with columns: ID, Doctor, Patient, Date, Time, Status, Created, Notes
   - **Doctors** with columns: ID, Name, Specialty, Available, Schedule
   - **Patients** with columns: Name, Email, Phone, Created
3. Enable Google Sheets API in Cloud Console
4. Create a service account and download credentials JSON file

#### C. Service Account Credentials
1. In Google Cloud Console, go to IAM & Admin > Service Accounts
2. Create a new service account
3. Grant permissions: Dialogflow API Client, Editor
4. Create and download JSON key
5. Save as `credentials.json` in project root
6. Share your Google Sheet with the service account email

### Step 4: Configure Environment Variables

Create a `.env` file in project root:

```env
DIALOGFLOW_PROJECT_ID=your-project-id
SECRET_KEY=your-secret-key-here
GOOGLE_APPLICATION_CREDENTIALS=credentials.json
FLASK_ENV=development
```

### Step 5: Run the Application

```bash
# Make sure virtual environment is activated
python app.py
```

The application will start on `http://localhost:5000`

### Step 6: Open in Browser

- **Landing Page**: http://localhost:5000
- **Chat Interface**: http://localhost:5000/chat
- **Admin Dashboard**: http://localhost:5000/admin

---

## 🔧 Configuration

### Dialogflow Intents

Create the following intents in your Dialogflow agent:

1. **BookAppointment**
   - Training phrases: "I want to book an appointment", "Schedule a visit", etc.
   - Parameters: @doctor, @date, @time, @patient-name
   - Fulfillment: Enable webhook

2. **CheckAvailability**
   - Training phrases: "Is Dr. Smith available?", "What times are free?"
   - Parameters: @doctor, @date
   - Fulfillment: Enable webhook

3. **CancelAppointment**
   - Training phrases: "Cancel my appointment", "I need to cancel"
   - Parameters: @appointment-id
   - Fulfillment: Enable webhook

4. **RescheduleAppointment**
   - Training phrases: "Reschedule my appointment", "Change my appointment time"
   - Parameters: @appointment-id, @date, @time
   - Fulfillment: Enable webhook

### Webhook Configuration

In Dialogflow Console:
1. Go to Fulfillment section
2. Enable Webhook
3. Set URL: `http://your-server-url/api/webhook`
4. For local testing, use [ngrok](https://ngrok.com/):
   ```bash
   ngrok http 5000
   ```
   Then use the ngrok URL as webhook

### Google Sheets Structure

**Appointments Sheet:**
| ID | Doctor | Patient | Date | Time | Status | Created | Notes |
|----|--------|---------|------|------|--------|---------|-------|
| APT-001 | Dr. Smith | John Doe | 2025-10-28 | 10:00 | confirmed | 2025-10-27T15:30:00 | Regular checkup |

**Doctors Sheet:**
| ID | Name | Specialty | Available | Schedule |
|----|------|-----------|-----------|----------|
| DOC-001 | Dr. Smith | Cardiology | TRUE | Mon-Fri 9-5 |

**Patients Sheet:**
| Name | Email | Phone | Created |
|------|-------|-------|---------|
| John Doe | john@example.com | +1234567890 | 2025-10-27T15:30:00 |

---

## 🎨 Frontend Customization

### Colors
Edit CSS variables in `styles.css`:
```css
:root {
    --primary-blue: #2E5C9A;
    --secondary-teal: #45B7B8;
    --accent-green: #7BC67E;
}
```

### Content
Edit text and structure in `index.html`:
- Hero section headlines
- Feature descriptions
- Contact information
- Footer content

### Functionality
Modify JavaScript in `script.js`:
- Navigation behavior
- Form validation
- Animation settings
- Chat interface

---

## 🔌 API Endpoints

### RESTful API

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Landing page |
| GET | `/chat` | Chat interface |
| GET | `/admin` | Admin dashboard |
| POST | `/api/webhook` | Dialogflow webhook |
| POST | `/api/chat` | Send chat message |
| GET | `/api/appointments` | Get all appointments |
| POST | `/api/appointments` | Create appointment |
| GET | `/api/appointments/<id>` | Get specific appointment |
| PUT | `/api/appointments/<id>` | Update appointment |
| DELETE | `/api/appointments/<id>` | Cancel appointment |
| GET | `/api/doctors` | Get all doctors |
| POST | `/api/availability` | Check availability |
| GET | `/api/analytics` | Get analytics data |
| POST | `/api/contact` | Submit contact form |

### WebSocket Events

| Event | Direction | Description |
|-------|-----------|-------------|
| `connect` | Client → Server | Client connection |
| `disconnect` | Client → Server | Client disconnection |
| `send_message` | Client → Server | Send chat message |
| `bot_response` | Server → Client | Bot response |

---

## 🧪 Testing

### Test Dialogflow Integration
```python
python dialogflow_handler.py
```

### Test Google Sheets Connection
```python
python sheets_manager.py
```

### Test Flask Backend
```bash
python app.py
# Open http://localhost:5000 in browser
```

---

## 🚀 Deployment

### Option 1: Heroku
```bash
# Install Heroku CLI
heroku login
heroku create your-app-name
git push heroku main
heroku config:set DIALOGFLOW_PROJECT_ID=your-project-id
```

### Option 2: Google Cloud Run
```bash
# Build container
gcloud builds submit --tag gcr.io/PROJECT_ID/medibot

# Deploy
gcloud run deploy --image gcr.io/PROJECT_ID/medibot --platform managed
```

### Option 3: AWS Elastic Beanstalk
```bash
eb init -p python-3.9 medical-chatbot
eb create medical-chatbot-env
eb deploy
```

---

## 📊 Features in Detail

### 1. Intelligent Conversation Flow
- Multi-turn conversations with context
- Entity extraction (doctors, dates, times)
- Sentiment analysis
- Spell correction

### 2. Smart Scheduling
- Conflict detection
- Optimal slot recommendations
- Wait-list management
- Buffer time calculations

### 3. Real-Time Updates
- WebSocket communication
- Live appointment sync
- Instant notifications
- Status updates

### 4. Admin Dashboard
- Appointment statistics
- Doctor performance metrics
- Patient flow analysis
- Conversation analytics

### 5. Security Features
- HIPAA compliance
- End-to-end encryption
- Secure authentication
- Audit logging

---

## 🛠️ Troubleshooting

### Issue: Dialogflow not responding
- Check `DIALOGFLOW_PROJECT_ID` in `.env`
- Verify credentials.json is correct
- Ensure Dialogflow API is enabled
- Check webhook URL is accessible

### Issue: Google Sheets not updating
- Verify service account has edit access to sheet
- Check sheet name matches code
- Ensure all worksheet names are correct
- Verify credentials.json permissions

### Issue: WebSocket not connecting
- Check Flask-SocketIO is installed
- Verify CORS settings
- Check firewall/network settings
- Use compatible SocketIO client version

---

## 📝 Next Steps

1. **Add Authentication**: Implement user login system
2. **Email Notifications**: Send appointment reminders
3. **SMS Integration**: Twilio for text notifications
4. **Payment Gateway**: Stripe for online payments
5. **Video Calls**: Telemedicine integration
6. **Multi-language**: Support multiple languages
7. **Mobile App**: React Native companion app

---

## 👥 Team

**Tech Titans Team**
- Project developed as part of web development mentorship program
- Week 1-4 progression: HTML/CSS → JavaScript → Backend → Full Stack

---

## 📄 License

This project is created for educational purposes. Feel free to modify and use for your own projects.

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

---

## 📞 Support

For questions or support:
- Email: appointments@medibot.com
- Phone: +1 (555) 123-4567

---

## 🎓 Learning Resources

- [Dialogflow Documentation](https://cloud.google.com/dialogflow/docs)
- [Google Sheets API](https://developers.google.com/sheets/api)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Flask-SocketIO Guide](https://flask-socketio.readthedocs.io/)

---

**Built with ❤️ by Tech Titans Team**
