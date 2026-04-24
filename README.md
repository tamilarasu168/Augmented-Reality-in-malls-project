# 🛍️ ARMall — Augmented Reality Shopping Mall Platform

A full-stack AR-powered virtual try-on platform for shopping malls, enabling customers to virtually try on clothing and accessories in real-time with AI-powered body tracking, precise fit simulation, and seamless e-commerce integration.

---

## 🏗️ Project Structure

```
ar-shopping/
├── backend/                    # Node.js + Express REST API
│   ├── config/
│   │   └── database.js         # MySQL connection pool
│   ├── middleware/
│   │   └── auth.js             # JWT authentication
│   ├── routes/
│   │   ├── auth.js             # Register / Login / Me
│   │   ├── products.js         # Product CRUD + size recommendation
│   │   ├── ar.js               # AR session management
│   │   ├── stores.js           # Mall store listings
│   │   ├── cart.js             # Shopping cart
│   │   ├── orders.js           # Order placement
│   │   ├── users.js            # User profile
│   │   └── analytics.js        # Analytics dashboard
│   ├── server.js               # Express app entry point
│   ├── .env.example            # Environment variable template
│   └── package.json
│
├── frontend/                   # React 18 SPA
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── App.jsx             # Main app with all pages & components
│   │   ├── store/
│   │   │   └── index.js        # Zustand global state (auth, cart, AR, products)
│   │   └── hooks/
│   │       └── useARBodyTracking.js  # TF.js body pose detection hook
│   └── package.json
│
└── database/
    └── schema.sql              # Complete MySQL schema + seed data
```

---

## 🚀 Tech Stack

| Layer | Technology |
|-------|-----------|
| **Frontend** | React 18, Zustand, Framer Motion, TensorFlow.js |
| **AR Engine** | TF.js Pose Detection, Three.js, WebGL, Canvas API |
| **Backend** | Node.js, Express, JWT Auth, Helmet, Rate Limiting |
| **Database** | MySQL 8.0 with full relational schema |
| **State Mgmt** | Zustand with persistence |
| **Styling** | Custom CSS-in-JS design system |

---

## ⚙️ Setup & Installation

### Prerequisites
- Node.js 18+
- MySQL 8.0+
- npm or yarn

---

### 1. Database Setup

```bash
# Log into MySQL
mysql -u root -p

# Run the schema
mysql> SOURCE /path/to/ar-shopping/database/schema.sql;
```

This creates:
- All 14 tables (users, products, variants, AR sessions, orders, etc.)
- Seed data: 2 malls, 4 stores, 8 products, 28 variants
- Performance indexes
- Analytics views

---

### 2. Backend Setup

```bash
cd ar-shopping/backend

# Install dependencies
npm install

# Create environment file
cp .env.example .env

# Edit .env with your database credentials
nano .env

# Start development server
npm run dev
```

The API will be running at `http://localhost:5000`

**Available API endpoints:**

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | User registration |
| POST | `/api/auth/login` | User login |
| GET | `/api/auth/me` | Get current user |
| GET | `/api/products` | List products (with filters) |
| GET | `/api/products/:id` | Product detail |
| POST | `/api/products/:id/size-recommendation` | AI size recommendation |
| POST | `/api/ar/session/start` | Start AR try-on session |
| POST | `/api/ar/session/:id/complete` | Complete with fit data |
| POST | `/api/ar/body-scan` | Process body measurements |
| GET | `/api/ar/history` | User's try-on history |
| POST | `/api/ar/session/:id/share` | Share AR look |
| GET | `/api/cart` | Get cart |
| POST | `/api/cart/add` | Add to cart |
| DELETE | `/api/cart/:itemId` | Remove from cart |
| GET | `/api/orders` | User orders |
| POST | `/api/orders` | Place order |
| GET | `/api/stores` | List stores |
| PUT | `/api/users/profile` | Update profile |
| GET | `/api/analytics/dashboard` | Analytics data |

---

### 3. Frontend Setup

```bash
cd ar-shopping/frontend

# Install dependencies
npm install

# Set API URL (optional, defaults to localhost:5000)
echo "REACT_APP_API_URL=http://localhost:5000/api" > .env

# Start development server
npm start
```

The app will be running at `http://localhost:3000`

---

## 📱 Features

### AR Virtual Try-On
- **Real-time body tracking** using TensorFlow.js MoveNet pose detection
- **Body landmark mapping** — 17 key points tracked per frame
- **Garment overlay rendering** with color and texture matching
- **Fit score calculation** — AI-powered 0–100 fit accuracy score
- **Size recommendations** based on body measurements
- **Per-zone fit analysis** — shoulders, chest, waist, length
- **Share AR looks** via unique session URL

### Shopping Experience
- **Product catalog** with multi-filter search (category, gender, price, AR)
- **Size guide** with brand-specific measurements
- **Color variant** switching in real-time AR view
- **Wishlist** management
- **Cart** with guest + authenticated sessions
- **One-click checkout** with address and payment

### Mall Directory
- **Store locator** with floor maps
- **AR mirror locations** across floors
- **E-commerce integration** (Shopify, WooCommerce, Magento)
- **Operating hours** and store info

### User Profile
- **Body measurements** storage for persistent size recommendations
- **Skin tone** detection for color matching
- **Try-on history** with saved looks
- **Order history** and tracking

---

## 🗄️ Database Schema Overview

```
users               → Authentication & body measurements
malls               → Shopping mall details
stores              → Individual stores in each mall
products            → Product catalog
product_variants    → Size × Color combinations
product_images      → Gallery + AR model assets
ar_tryon_sessions   → Every AR session with fit data
wishlists           → User saved products
cart_items          → Active shopping cart
orders              → Placed orders
order_items         → Per-product order lines
reviews             → Product reviews with fit ratings
size_guides         → Brand size charts
notifications       → User notifications
analytics_events    → Event tracking for insights
```

### Key Views
- `v_product_performance` — Revenue + try-on stats per product
- `v_ar_conversion_rate` — AR try-on to purchase conversion rates

---

## 🔐 Security

- **JWT authentication** with 7-day expiry
- **bcrypt** password hashing (12 rounds)
- **Helmet.js** security headers
- **Rate limiting** — 200 requests per 15 minutes
- **Input validation** via express-validator
- **CORS** configured for frontend origin only
- **SQL injection prevention** via parameterized queries

---

## 📊 AR Body Tracking Architecture

```
Camera Feed
    │
    ▼
TF.js Pose Detection (MoveNet)
    │
    ▼
17 Body Landmarks Extracted
    │
    ├──► Body Measurement Calculator
    │         └── chest, waist, hips, shoulder width, inseam
    │
    ├──► Size Recommendation Engine
    │         └── Matches measurements to brand size charts
    │
    ├──► Fit Score Calculator
    │         └── Per-zone analysis (0-100 score)
    │
    └──► WebGL Garment Renderer
              └── Overlays 3D model onto body landmarks
```

---

## 🔗 E-Commerce Integration

The platform integrates with external e-commerce platforms:

```javascript
// Shopify Integration Example
{
  ecommerce_platform: "shopify",
  ecommerce_api_key: "your_key",
  ecommerce_product_id: "shopify_product_id",
  ecommerce_url: "https://store.myshopify.com/products/item"
}
```

Supported platforms: Shopify, WooCommerce, Magento, BigCommerce, Custom APIs

---

## 📈 Analytics Tracked

- `page_view` — Page visits
- `product_view` — Product detail views
- `ar_start` — AR session started
- `ar_complete` — AR session completed with fit data
- `add_to_cart` — Items added to cart
- `purchase` — Completed orders
- `search` — Search queries
- `share` — Shared AR looks

---

## 🛠️ Production Deployment

```bash
# Backend — Build for production
NODE_ENV=production node server.js

# Frontend — Build static files
npm run build
# Deploy /build to CDN or static hosting (Vercel, Netlify, S3)

# Recommended: Use PM2 for backend process management
npm install -g pm2
pm2 start server.js --name "ar-shopping-api"
```

### Environment Variables for Production

```env
NODE_ENV=production
JWT_SECRET=<strong-random-256-bit-secret>
DB_HOST=your-rds-endpoint.amazonaws.com
DB_PASSWORD=<strong-db-password>
FRONTEND_URL=https://your-domain.com
AWS_ACCESS_KEY_ID=<key>
AWS_SECRET_ACCESS_KEY=<secret>
STORAGE_BUCKET=your-ar-assets-bucket
```

---

## 📄 License

MIT License — Built for educational and commercial use.
