import express from 'express';
import cors from 'cors';
import multer from 'multer';
import sqlite3 from 'sqlite3';
import { open } from 'sqlite';
import path from 'path';
import fs from 'fs';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const app = express();
app.use(cors());
app.use(express.json());
app.use('/uploads', express.static(path.join(__dirname, 'uploads')));

// Ensure uploads folder exists
if (!fs.existsSync(path.join(__dirname, 'uploads'))) {
  fs.mkdirSync(path.join(__dirname, 'uploads'));
}

const storage = multer.diskStorage({
  destination: function (req, file, cb) {
    cb(null, path.join(__dirname, 'uploads'));
  },
  filename: function (req, file, cb) {
    cb(null, Date.now() + '-' + file.originalname.replace(/\s+/g, '_'));
  }
});

const upload = multer({ storage: storage });

let db;
async function initDb() {
  db = await open({
    filename: path.join(__dirname, 'data.db'),
    driver: sqlite3.Database
  });

  await db.exec(`
    CREATE TABLE IF NOT EXISTS clothes (
      id TEXT PRIMARY KEY,
      name TEXT,
      category TEXT,
      color TEXT,
      fabric TEXT,
      care TEXT,
      location TEXT,
      image TEXT,
      lastWorn TEXT,
      lastWashed TEXT,
      isFavorite INTEGER DEFAULT 0,
      inBasket INTEGER DEFAULT 0
    )
  `);

  // Seed data if empty
  const row = await db.get("SELECT count(*) as count FROM clothes");
  if (row.count === 0) {
    const initialClothes = [
      {
        id: 'CL-1042',
        name: 'Oxford Button-Down Shirt',
        category: 'Topwear',
        color: 'Sky Blue',
        fabric: 'Cotton Oxford',
        care: 'Cold wash, hang dry',
        location: 'Wardrobe A - Row 2',
        image: 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?q=80&w=1400&auto=format&fit=crop'
      },
      {
        id: 'CL-2218',
        name: 'Selvedge Denim Jeans',
        category: 'Bottomwear',
        color: 'Indigo',
        fabric: 'Selvedge Denim',
        care: 'Wash inside out, low heat',
        location: 'Wardrobe B - Shelf 1',
        image: 'https://images.unsplash.com/photo-1541099649105-f69ad21f3246?q=80&w=1400&auto=format&fit=crop'
      },
      {
        id: 'CL-3309',
        name: 'Cashmere Crewneck',
        category: 'Knitwear',
        color: 'Charcoal',
        fabric: 'Cashmere',
        care: 'Dry clean only',
        location: 'Wardrobe A - Shelf 3',
        image: 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?q=80&w=1400&auto=format&fit=crop'
      },
      {
        id: 'CL-4411',
        name: 'Tailored Blazer',
        category: 'Outerwear',
        color: 'Navy',
        fabric: 'Wool Blend',
        care: 'Steam, spot clean',
        location: 'Wardrobe C - Rail 1',
        image: 'https://images.unsplash.com/photo-1495105787522-5334e3ffa0ef?q=80&w=1400&auto=format&fit=crop'
      }
    ];

    for (const c of initialClothes) {
      await db.run(
        'INSERT INTO clothes (id, name, category, color, fabric, care, location, image, lastWorn, lastWashed, isFavorite, inBasket) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)',
        [c.id, c.name, c.category, c.color, c.fabric, c.care, c.location, c.image, '2 days ago', '10 days ago', 0, 0]
      );
    }
  }
}

initDb();

const generateMockDetails = () => {
  const categories = ['Topwear', 'Bottomwear', 'Outerwear', 'Knitwear', 'Footwear'];
  const colors = ['Navy', 'Charcoal', 'Sky Blue', 'White', 'Black', 'Olive', 'Beige'];
  const fabrics = ['Cotton', 'Denim', 'Wool', 'Polyester', 'Silk', 'Linen'];
  
  return {
    name: "AI Detected Cloth",
    category: categories[Math.floor(Math.random() * categories.length)],
    color: colors[Math.floor(Math.random() * colors.length)],
    fabric: fabrics[Math.floor(Math.random() * fabrics.length)],
    care: "Machine wash cold",
    location: "Wardrobe A"
  };
};

app.post('/api/detect', upload.single('image'), (req, res) => {
  if (!req.file) {
    return res.status(400).json({ error: 'No image uploaded' });
  }
  const imageUrl = `http://localhost:5000/uploads/${req.file.filename}`;
  const details = generateMockDetails();
  
  res.json({
    ...details,
    image: imageUrl,
    id: 'CL-' + Math.floor(1000 + Math.random() * 9000),
    lastWorn: 'Today',
    lastWashed: 'Today'
  });
});

app.post('/api/wardrobe', async (req, res) => {
  const { id, name, category, color, fabric, care, location, image, lastWorn, lastWashed } = req.body;
  
  try {
    await db.run(
      'INSERT INTO clothes (id, name, category, color, fabric, care, location, image, lastWorn, lastWashed) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)',
      [id, name, category, color, fabric, care, location, image, lastWorn || 'Today', lastWashed || 'Today']
    );
    res.json({ success: true, id });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

app.get('/api/wardrobe', async (req, res) => {
  const clothes = await db.all('SELECT * FROM clothes');
  res.json(clothes.map(c => ({
    ...c,
    isFavorite: Boolean(c.isFavorite),
    inBasket: Boolean(c.inBasket)
  })));
});

// Toggle Favorite
app.post('/api/wardrobe/:id/favorite', async (req, res) => {
  const { id } = req.params;
  const cloth = await db.get('SELECT isFavorite FROM clothes WHERE id = ?', [id]);
  if (!cloth) return res.status(404).json({ error: 'Not found' });
  
  const newFav = cloth.isFavorite ? 0 : 1;
  await db.run('UPDATE clothes SET isFavorite = ? WHERE id = ?', [newFav, id]);
  res.json({ success: true, isFavorite: Boolean(newFav) });
});

// Toggle Basket
app.post('/api/wardrobe/:id/basket', async (req, res) => {
  const { id } = req.params;
  const cloth = await db.get('SELECT inBasket FROM clothes WHERE id = ?', [id]);
  if (!cloth) return res.status(404).json({ error: 'Not found' });
  
  const newBasket = cloth.inBasket ? 0 : 1;
  await db.run('UPDATE clothes SET inBasket = ? WHERE id = ?', [newBasket, id]);
  res.json({ success: true, inBasket: Boolean(newBasket) });
});

app.get('/api/favorites', async (req, res) => {
  const clothes = await db.all('SELECT * FROM clothes WHERE isFavorite = 1');
  res.json(clothes.map(c => ({
    ...c,
    isFavorite: Boolean(c.isFavorite),
    inBasket: Boolean(c.inBasket)
  })));
});

const PORT = 5000;
app.listen(PORT, () => {
  console.log(`Backend running on http://localhost:${PORT}`);
});
