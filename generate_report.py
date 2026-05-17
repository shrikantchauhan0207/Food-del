from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

content = {
    'title': 'Food Delivery Web Application Project Report',
    'author': 'MERN Food Delivery App',
    'institution': 'MCA / BCA Project Submission',
    'year': '2024',
}

def add_heading(doc, level, text):
    doc.add_heading(text, level=level)


def add_para(doc, text, style=None, align=None):
    p = doc.add_paragraph(text)
    if style:
        p.style = style
    if align:
        p.alignment = align
    return p


doc = Document()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run(content['title'] + '\n')
run.bold = True
run.font.size = Pt(24)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('Submitted By:\nStudent Name\nDepartment of Computer Applications\n' + content['year'])
run.font.size = Pt(14)

doc.add_page_break()

add_heading(doc, 1, 'Certificate')
add_para(doc, 'This is to certify that the project entitled "Food Delivery Web Application" has been carried out by the student under our supervision. The project work is original and has not been submitted to any other university or institution for any degree or diploma.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

doc.add_page_break()

add_heading(doc, 1, 'Acknowledgement')
add_para(doc, 'I would like to express my sincere gratitude to my project guide and all faculty members for their valuable guidance and support during this project. I also appreciate the help of my friends and family for their encouragement throughout the development of this application.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

doc.add_page_break()

add_heading(doc, 1, 'Abstract')
add_para(doc, 'This project report describes the design and implementation of a Food Delivery Web Application built using the MERN stack. The application allows customers to browse food items, add them to a shopping cart, place orders, make online payments with Stripe, and view order history. An admin dashboard is included for managing menu items and updating order statuses. The report documents system architecture, database design, APIs, authentication, and testing.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

doc.add_page_break()

add_heading(doc, 1, 'Table of Contents')
for title in [
    '1. Introduction',
    '2. Background',
    '3. Problem Statement',
    '4. Proposed Solution',
    '5. Scope and Objectives',
    '6. Existing System',
    '7. Proposed System',
    '8. Advantages of Proposed System',
    '9. Technology Stack',
    '10. System Architecture',
    '11. Workflow Explanation',
    '12. Database Schema',
    '13. Module Explanation',
    '14. Implementation Details',
    '15. API Flow Explanation',
    '16. Authentication Flow',
    '17. Screenshots Explanation',
    '18. Testing and Test Cases',
    '19. Results and Discussion',
    '20. Conclusion',
    '21. Future Enhancements',
    '22. References'
]:
    add_para(doc, title)

doc.add_page_break()

add_heading(doc, 1, '1. Introduction')
add_para(doc, 'The Food Delivery Web Application is a digital ordering system that connects customers with restaurant menu items through a responsive web interface. It uses React for the customer-facing experience, Node.js and Express for backend services, MongoDB for data persistence, and Stripe for payment processing.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, 1, '2. Background')
add_para(doc, 'The project addresses the need for an efficient online food ordering system where users can browse menu items, maintain a cart, make secure payments, and track their orders. It is designed as a full-stack MERN application with a separate admin panel for menu and order management.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, 1, '3. Problem Statement')
add_para(doc, 'Customers require a convenient platform to order food online and track order status, while restaurant administrators need a secure dashboard to manage menu items, monitor orders, and update delivery status. Existing manual or partially digital systems lack real-time update capability, centralized administration, and integrated payment processing.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, 1, '4. Proposed Solution')
add_para(doc, 'The proposed solution is a complete food delivery web application with separate user and admin interfaces. The customer app supports authentication, menu browsing, cart management, checkout, payment through Stripe, and order history. The admin dashboard provides menu management, food upload, food removal, and order status updates.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, 1, '5. Scope and Objectives')
add_para(doc, 'The primary objective is to build a deployable food delivery application that demonstrates full-stack web development skills. Key aims include:', align=WD_ALIGN_PARAGRAPH.JUSTIFY)
for point in [
    'Implement user registration and login using JWT authentication.',
    'Create a product catalog with CRUD operations from the admin panel.',
    'Build cart and checkout flows with order persistence.',
    'Integrate Stripe payment workflow.',
    'Provide order tracking for customers and status update functionality for admin users.'
]:
    add_para(doc, '• ' + point)

add_heading(doc, 1, '6. Existing System')
add_para(doc, 'Prior systems often rely on offline order taking or limited web presence. Many existing interfaces do not provide a complete end-to-end ordering workflow, lack secure payment integration, and do not support administrative management of menu contents and order status tracking.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, 1, '7. Proposed System')
add_para(doc, 'This system delivers a modern web-based food ordering experience with distinct customer and administrator modules. It centralizes food item data in MongoDB, exposes REST APIs through Express, authenticates users with JWT, and captures payment via Stripe. The frontend uses React for dynamic page rendering and state management.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, 1, '8. Advantages of Proposed System')
for point in [
    'Fast and responsive user interface using React.',
    'Secure authentication and authorization with JWT.',
    'Centralized backend service using Node.js and Express.',
    'MongoDB storage for flexible menu and order records.',
    'Integrated payment workflow using Stripe Checkout.',
    'Admin panel for managing food items and order status updates.'
]:
    add_para(doc, '• ' + point)

add_heading(doc, 1, '9. Technology Stack')
add_para(doc, 'The project uses a MERN technology stack with additional libraries for authentication, payment, and file handling.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)
add_heading(doc, 2, '9.1 Frontend Technologies')
add_para(doc, '• React.js\n• React Router DOM\n• Axios\n• CSS\n• Vite', align=WD_ALIGN_PARAGRAPH.LEFT)
add_heading(doc, 2, '9.2 Backend Technologies')
add_para(doc, '• Node.js\n• Express.js\n• MongoDB with Mongoose\n• JSON Web Token (JWT)\n• bcrypt for password hashing\n• multer for image upload\n• Stripe for payment checkout\n• dotenv for environment variables\n• CORS and body-parser', align=WD_ALIGN_PARAGRAPH.LEFT)
add_heading(doc, 2, '9.3 Database Technologies')
add_para(doc, '• MongoDB as the primary database.\n• Mongoose schemas and models to manage user, food, and order collections.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)
add_heading(doc, 2, '9.4 Security Features')
add_para(doc, '• Password hashing with bcrypt to protect user passwords.\n• JWT-based token authentication to protect cart and order APIs.\n• Backend route protection through authentication middleware.\n• Input validation for registration email format and password strength.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, 1, '10. System Architecture')
add_para(doc, 'The application architecture is divided into three layers: frontend, backend, and database. The customer-facing React app runs independently from the admin React app. Both connect to a shared Express backend running on Node.js. The backend routes handle business logic and persist data to MongoDB.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, 1, '11. Workflow Explanation')
add_para(doc, 'The workflow begins when the user opens the React frontend. The application fetches available menu items and loads cart state from the backend if a JWT token is present. Users register or login through the LoginPopup component, which sends credentials to /api/user/register or /api/user/login. After authentication, users select food, modify cart quantities, complete a delivery form, and proceed to checkout. The backend creates an order record, initiates a Stripe session, and redirects the user to Stripe Checkout. After payment, the Verify page confirms the transaction and updates order payment status. Admin users use the admin app to add, list, and remove food items and to update order status from the /api/order/status endpoint.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, 1, '12. Database Schema')
add_para(doc, 'The MongoDB database contains three main collections: users, foods, and orders.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)
add_heading(doc, 2, '12.1 User Collection (users)')
add_para(doc, 'Defined in backend/models/userModel.js. Stores registered user details and cart state.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)
add_para(doc, 'Fields: name (String), email (String, unique), password (String, hashed), cartData (Object, default {}).', align=WD_ALIGN_PARAGRAPH.LEFT)
add_heading(doc, 2, '12.2 Food Collection (foods)')
add_para(doc, 'Defined in backend/models/foodModel.js. Stores menu items available for customers.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)
add_para(doc, 'Fields: name (String), description (String), price (Number), image (String), category (String).', align=WD_ALIGN_PARAGRAPH.LEFT)
add_heading(doc, 2, '12.3 Order Collection (orders)')
add_para(doc, 'Defined in backend/models/orderModel.js. Stores orders placed by users.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)
add_para(doc, 'Fields: userId (String), items (Array), amount (Number), address (Object), status (String, default "Food Processing"), date (Date), payment (Boolean, default false).', align=WD_ALIGN_PARAGRAPH.LEFT)

add_heading(doc, 1, '13. Module Explanation')
add_heading(doc, 2, '13.1 Backend Modules')
add_para(doc, '• backend/server.js: application entry point, configures middleware, database connection, and API routes.\n• backend/config/db.js: connects to MongoDB at mongodb://localhost:27017/food-del.\n• backend/routes: defines route groups for /api/user, /api/food, /api/cart, and /api/order.\n• backend/controllers: implements business logic for user auth, food management, cart operations, order placement, payment verification, and order status updates.\n• backend/middleware/auth.js: verifies JWT tokens and injects the authenticated user id into request body.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)
add_heading(doc, 2, '13.2 Frontend Modules')
add_para(doc, '• frontend/src/App.jsx: defines customer-facing routes and controls login popup state.\n• frontend/src/main.jsx: wraps the app in BrowserRouter and StoreContextProvider.\n• frontend/src/components/context/StoreContext.jsx: central state manager for cart data, token, and backend URL. Handles cart API calls and token persistence.\n• frontend/src/components/LoginPopup/LoginPopup.jsx: login and registration form for customers.\n• frontend/src/components/Navbar/Navbar.jsx: navigation bar with login/logout controls and cart icon.\n• frontend/src/pages/Home/Home.jsx: main landing page with header, category filters, and food display.\n• frontend/src/pages/Cart/Cart.jsx: displays current cart contents and summary totals.\n• frontend/src/pages/PlaceOrder/PlaceOrder.jsx: delivery form and checkout initiation.\n• frontend/src/pages/Verify/Verify.jsx: verifies Stripe payment result and redirects the user.\n• frontend/src/pages/MyOrders/MyOrders.jsx: retrieves and displays the user order history.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)
add_heading(doc, 2, '13.3 Admin Modules')
add_para(doc, '• admin/src/App.jsx: admin application shell with routes for add food, list food, and orders.\n• admin/src/pages/Add/Add.jsx: form for uploading new food items and submitting them to /api/food/add.\n• admin/src/pages/List/List.jsx: lists current foods and removes items via /api/food/remove.\n• admin/src/pages/Orders/Orders.jsx: lists all orders and updates status using /api/order/status.\n• admin/src/components/Sidebar/Sidebar.jsx and admin/src/components/Navbar/Navbar.jsx: admin navigation interface with menu options.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, 1, '14. Implementation Details')
add_para(doc, 'The backend uses ES module syntax and Express middleware. User passwords are hashed using bcrypt before storage. The registration controller validates email format via validator and ensures password length is at least eight characters. The cart is stored in the user document under cartData, making cart persistence user-specific. Food items are uploaded using multer and saved to the backend uploads directory; image filenames are stored in the food document. Order placement uses Stripe Checkout sessions to collect payment, and the order is saved before redirection. If payment succeeds, the Verify endpoint updates payment status; if it fails, the order document is deleted.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, 1, '15. API Flow Explanation')
add_para(doc, 'The Express backend exposes the following API endpoints:', align=WD_ALIGN_PARAGRAPH.JUSTIFY)
api_table = doc.add_table(rows=1, cols=3)
api_table.style = 'Light Shading Accent 1'
hdr_cells = api_table.rows[0].cells
hdr_cells[0].text = 'Endpoint'
hdr_cells[1].text = 'Method'
hdr_cells[2].text = 'Description'
rows = [
    ('/api/user/register', 'POST', 'Registers a new user, validates email, hashes password, returns JWT token.'),
    ('/api/user/login', 'POST', 'Authenticates an existing user and returns JWT token.'),
    ('/api/food/add', 'POST', 'Admin uploads a new food item image and metadata.'),
    ('/api/food/list', 'GET', 'Returns all food menu items.'),
    ('/api/food/remove', 'POST', 'Deletes a menu item and removes its image file.'),
    ('/api/cart/add', 'POST', 'Adds an item quantity to the authenticated user cart.'),
    ('/api/cart/remove', 'POST', 'Reduces a cart item quantity.'),
    ('/api/cart/get', 'POST', 'Fetches the authenticated user cart state.'),
    ('/api/order/place', 'POST', 'Creates an order record, clears cart, and starts Stripe checkout.'),
    ('/api/order/verify', 'POST', 'Validates Stripe result and updates or deletes the order.'),
    ('/api/order/userorders', 'POST', 'Returns orders for the authenticated user.'),
    ('/api/order/list', 'GET', 'Returns all orders for admin review.'),
    ('/api/order/status', 'POST', 'Updates order status from the admin panel.'),
]
for endpoint, method, desc in rows:
    row = api_table.add_row().cells
    row[0].text = endpoint
    row[1].text = method
    row[2].text = desc

add_heading(doc, 1, '16. Authentication Flow')
add_para(doc, 'The authentication flow uses JWT tokens. When a user registers or logs in via frontend/src/components/LoginPopup/LoginPopup.jsx, the backend routes call backend/controllers/userController.js. If authentication succeeds, the server returns a JWT token signed with the secret from backend/.env. The frontend stores the token in localStorage and sends it in the headers of protected requests to /api/cart and /api/order/userorders. The backend middleware in backend/middleware/auth.js verifies the token and attaches the userId to req.body before allowing the request.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, 1, '17. Screenshots Explanation')
add_para(doc, 'The report can include the following screens for illustration: Home Page, Login / Registration Popup, Cart Page, Place Order Page, Verify Page, My Orders Page, Admin Add Page, Admin List Page, and Admin Orders Page. Screenshots help visualize how the user and admin flows work in the application.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, 1, '18. Testing and Test Cases')
add_heading(doc, 2, '18.1 Functional Testing')
add_para(doc, 'Functional tests should cover core user flows including registration, login, cart operations, checkout flow, payment verification, and order history retrieval. Admin flows should include item upload, item removal, order listing, and order status changes.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)
add_heading(doc, 2, '18.2 Non-Functional Testing')
add_para(doc, 'Non-functional tests include performance checks for page load times, responsiveness across devices, and stability of backend endpoints under normal usage. Code quality and maintainability are improved through modular React components and a clear separation of backend controllers, routes, and models.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)
add_heading(doc, 2, '18.3 Security Testing')
add_para(doc, 'Security testing focuses on ensuring passwords are hashed, tokens are required for protected APIs, and file upload inputs are handled via multer. The use of JWT helps prevent unauthorized access to cart and order APIs.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, 1, '19. Results and Discussion')
add_para(doc, 'The implementation results in a working online food ordering application with customer and admin modules. It demonstrates end-to-end data flow, secure authentication, menu management, and Stripe payment integration. Testing should validate that orders are recorded in MongoDB and that status changes reflect correctly in both the admin dashboard and user order history.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, 1, '20. Conclusion')
add_para(doc, 'This project successfully builds a modern MERN food delivery application suitable for an academic mini or major project submission. It combines frontend user experience with backend data management, authentication, payment processing, and administrative controls.', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

add_heading(doc, 1, '21. Future Enhancements')
for item in [
    'Add role-based login to separate customer and admin access control.',
    'Implement real-time order tracking with WebSockets.',
    'Add search, filtering, and sorting for menu items.',
    'Introduce product ratings and reviews.',
    'Improve payment flow to support saved payment methods and receipts.',
    'Add deployment scripts and Docker support for production release.'
]:
    add_para(doc, '• ' + item)

add_heading(doc, 1, '22. References')
add_para(doc, '• MERN Stack Documentation\n• Stripe API Documentation\n• Express.js and MongoDB official guides\n• React Router DOM documentation\n• bcrypt and JWT authentication tutorials', align=WD_ALIGN_PARAGRAPH.JUSTIFY)

output_docx = 'Food_Delivery_Project_Report.docx'
doc.save(output_docx)

with open('Food_Delivery_Project_Report.md', 'w', encoding='utf-8') as f:
    f.write('# ' + content['title'] + '\n\n')
    f.write('**Author:** ' + content['author'] + '\n\n')
    f.write('**Institution:** ' + content['institution'] + '\n\n')
    f.write('**Year:** ' + content['year'] + '\n\n')
    f.write('## Abstract\n')
    f.write('This project report describes the design and implementation of a Food Delivery Web Application built using the MERN stack. The application allows customers to browse food items, add them to a shopping cart, place orders, make online payments with Stripe, and view order history. An admin dashboard is included for managing menu items and updating order statuses. The report documents system architecture, database design, APIs, authentication, and testing.\n\n')
    f.write('## Contents\n')
    for title in [
        'Introduction', 'Background', 'Problem Statement', 'Proposed Solution', 'Scope and Objectives', 'Existing System', 'Proposed System', 'Advantages of Proposed System', 'Technology Stack', 'System Architecture', 'Workflow Explanation', 'Database Schema', 'Module Explanation', 'Implementation Details', 'API Flow Explanation', 'Authentication Flow', 'Screenshots Explanation', 'Testing and Test Cases', 'Results and Discussion', 'Conclusion', 'Future Enhancements', 'References']:
        f.write('- ' + title + '\n')
    f.write('\n')
    f.write('## Note\nThe report is based on the actual codebase in the `mern-food-delivery-app` folder and references key backend and frontend source files.\n')

print('Created', output_docx, 'and Food_Delivery_Project_Report.md')
