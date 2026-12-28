export interface Category {
  id: string;
  name: string;
  image: string;
  group: 'left' | 'right';
}

export interface Product {
  id: string;
  name: string;
  category: string;
  categoryId: string;
  subtitle: string;
  image: string;
  brand: string;
  price: number;
}

export const CATEGORIES: Category[] = [
  {
    id: 'coffee-tea',
    name: 'Coffee & tea',
    image: '/images/cat-coffee-tea.jpg',
    group: 'left',
  },
  {
    id: 'snacks',
    name: 'Snacks',
    image: '/images/cat-snacks.jpg',
    group: 'left',
  },
  {
    id: 'pantry',
    name: 'Pantry',
    image: '/images/cat-pantry.jpg',
    group: 'left',
  },
  {
    id: 'beverages',
    name: 'Beverages',
    image: '/images/cat-beverages.jpg',
    group: 'left',
  },
  {
    id: 'breakfast',
    name: 'Breakfast',
    image: '/images/cat-coffee-tea.jpg',
    group: 'left',
  },
  {
    id: 'nuts-seeds',
    name: 'Nuts & seeds',
    image: '/images/cat-snacks.jpg',
    group: 'left',
  },
  {
    id: 'oils-sauces',
    name: 'Oils & sauces',
    image: '/images/cat-pantry.jpg',
    group: 'left',
  },
  {
    id: 'sparkling-drinks',
    name: 'Sparkling drinks',
    image: '/images/cat-beverages.jpg',
    group: 'left',
  },
  {
    id: 'personal-care',
    name: 'Personal care',
    image: '/images/cat-personal-care.jpg',
    group: 'right',
  },
  {
    id: 'home-essentials',
    name: 'Home essentials',
    image: '/images/cat-home-essentials.jpg',
    group: 'right',
  },
  {
    id: 'cleaning-supplies',
    name: 'Cleaning supplies',
    image: '/images/cat-cleaning-supplies.jpg',
    group: 'right',
  },
  {
    id: 'pet-supplies',
    name: 'Pet supplies',
    image: '/images/cat-pet-supplies.jpg',
    group: 'right',
  },
  {
    id: 'bath-body',
    name: 'Bath & body',
    image: '/images/cat-personal-care.jpg',
    group: 'right',
  },
  {
    id: 'kitchenware',
    name: 'Kitchenware',
    image: '/images/cat-home-essentials.jpg',
    group: 'right',
  },
  {
    id: 'laundry',
    name: 'Laundry',
    image: '/images/cat-cleaning-supplies.jpg',
    group: 'right',
  },
  {
    id: 'pet-treats',
    name: 'Pet treats',
    image: '/images/cat-pet-supplies.jpg',
    group: 'right',
  },
];

export const PRODUCTS: Product[] = [
  {
    id: 'dav-1',
    name: 'Davidoff Espresso',
    category: 'Coffee & tea',
    categoryId: 'coffee-tea',
    subtitle: 'Espresso 57 · Instant coffee',
    image: '/images/prod-davidoff-espresso.jpg',
    brand: 'Davidoff',
    price: 11.49,
  },
  {
    id: 'dav-2',
    name: 'Davidoff Rich Aroma',
    category: 'Coffee & tea',
    categoryId: 'coffee-tea',
    subtitle: 'Rich Aroma · Instant coffee',
    image: '/images/prod-davidoff-rich-aroma.jpg',
    brand: 'Davidoff',
    price: 10.99,
  },
  {
    id: 'dav-3',
    name: 'Davidoff Fine Aroma',
    category: 'Coffee & tea',
    categoryId: 'coffee-tea',
    subtitle: 'Fine Aroma · Instant coffee',
    image: '/images/prod-davidoff-fine-aroma.jpg',
    brand: 'Davidoff',
    price: 10.99,
  },
  {
    id: 'dav-4',
    name: 'Davidoff Crema Intense',
    category: 'Coffee & tea',
    categoryId: 'coffee-tea',
    subtitle: 'Crema Intense · Instant coffee',
    image: '/images/prod-davidoff-crema.jpg',
    brand: 'Davidoff',
    price: 11.99,
  },
  {
    id: 'dav-5',
    name: 'Davidoff Espresso 57 Dark Roast',
    category: 'Coffee & tea',
    categoryId: 'coffee-tea',
    subtitle: 'Dark Roast · Ground beans',
    image: '/images/prod-davidoff-espresso.jpg',
    brand: 'Davidoff',
    price: 13.49,
  },
  {
    id: 'dav-6',
    name: 'Davidoff Rich Aroma Refill',
    category: 'Coffee & tea',
    categoryId: 'coffee-tea',
    subtitle: 'Rich Aroma · Value pack',
    image: '/images/prod-davidoff-rich-aroma.jpg',
    brand: 'Davidoff',
    price: 18.99,
  },
  {
    id: 'dav-7',
    name: 'Davidoff Fine Aroma Decaf',
    category: 'Coffee & tea',
    categoryId: 'coffee-tea',
    subtitle: 'Smooth Decaf · Instant coffee',
    image: '/images/prod-davidoff-fine-aroma.jpg',
    brand: 'Davidoff',
    price: 11.79,
  },
  {
    id: 'dav-8',
    name: 'Davidoff Crema Gold Reserve',
    category: 'Coffee & tea',
    categoryId: 'coffee-tea',
    subtitle: 'Gold Reserve · Instant coffee',
    image: '/images/prod-davidoff-crema.jpg',
    brand: 'Davidoff',
    price: 12.99,
  },
  {
    id: 'cof-1',
    name: 'Single Origin Morning Blend',
    category: 'Coffee & tea',
    categoryId: 'coffee-tea',
    subtitle: 'Medium roast · Whole beans',
    image: '/images/cat-coffee-tea.jpg',
    brand: 'Hearth & Bean',
    price: 14.5,
  },
  {
    id: 'snk-1',
    name: 'Sea Salt Pretzel Twists',
    category: 'Snacks',
    categoryId: 'snacks',
    subtitle: 'Baked crisp · 250g bag',
    image: '/images/cat-snacks.jpg',
    brand: 'CrispCo',
    price: 4.29,
  },
  {
    id: 'snk-2',
    name: 'Roasted Whole Almonds',
    category: 'Snacks',
    categoryId: 'snacks',
    subtitle: 'Lightly salted · 300g pack',
    image: '/images/cat-snacks.jpg',
    brand: 'Orchard Nuts',
    price: 6.49,
  },
  {
    id: 'snk-3',
    name: 'Sweet & Salty Trail Mix',
    category: 'Snacks',
    categoryId: 'snacks',
    subtitle: 'Pretzels & almonds · 200g',
    image: '/images/cat-snacks.jpg',
    brand: 'TrailCraft',
    price: 5.19,
  },
  {
    id: 'pan-1',
    name: 'Artisan Durum Spaghetti',
    category: 'Pantry',
    categoryId: 'pantry',
    subtitle: 'Bronze-die cut · 500g',
    image: '/images/cat-pantry.jpg',
    brand: 'Casa Verde',
    price: 3.49,
  },
  {
    id: 'pan-2',
    name: 'Extra Virgin Olive Oil',
    category: 'Pantry',
    categoryId: 'pantry',
    subtitle: 'Cold pressed · 500ml glass',
    image: '/images/cat-pantry.jpg',
    brand: 'Soleia',
    price: 12.99,
  },
  {
    id: 'pan-3',
    name: 'Heirloom Vine Tomatoes',
    category: 'Pantry',
    categoryId: 'pantry',
    subtitle: 'Fresh harvest · 600g',
    image: '/images/cat-pantry.jpg',
    brand: 'Meadow Farm',
    price: 4.79,
  },
  {
    id: 'bev-1',
    name: 'Sparkling Mineral Water',
    category: 'Beverages',
    categoryId: 'beverages',
    subtitle: 'Natural carbonation · 750ml',
    image: '/images/cat-beverages.jpg',
    brand: 'Glacier Pure',
    price: 2.99,
  },
  {
    id: 'bev-2',
    name: 'Lime Infused Soda Water',
    category: 'Beverages',
    categoryId: 'beverages',
    subtitle: 'Zero sugar · 4-pack glass',
    image: '/images/cat-beverages.jpg',
    brand: 'BrightFizz',
    price: 6.99,
  },
  {
    id: 'pc-1',
    name: 'Rosewater Hand Wash',
    category: 'Personal care',
    categoryId: 'personal-care',
    subtitle: 'Gentle botanicals · 300ml',
    image: '/images/cat-personal-care.jpg',
    brand: 'SoftLoom',
    price: 8.49,
  },
  {
    id: 'pc-2',
    name: 'Shea Butter Soap Bar',
    category: 'Personal care',
    categoryId: 'personal-care',
    subtitle: 'Triple milled · 150g',
    image: '/images/cat-personal-care.jpg',
    brand: 'SoftLoom',
    price: 5.29,
  },
  {
    id: 'he-1',
    name: 'Stoneware Serving Bowls',
    category: 'Home essentials',
    categoryId: 'home-essentials',
    subtitle: 'Matte ivory · Set of 2',
    image: '/images/cat-home-essentials.jpg',
    brand: 'Nordic Clay',
    price: 24.99,
  },
  {
    id: 'he-2',
    name: 'Washed Linen Kitchen Towel',
    category: 'Home essentials',
    categoryId: 'home-essentials',
    subtitle: '100% flax linen · Natural',
    image: '/images/cat-home-essentials.jpg',
    brand: 'Nordic Clay',
    price: 14.0,
  },
  {
    id: 'cl-1',
    name: 'Mint Multi-Surface Spray',
    category: 'Cleaning supplies',
    categoryId: 'cleaning-supplies',
    subtitle: 'Plant-derived · 500ml',
    image: '/images/cat-cleaning-supplies.jpg',
    brand: 'ClearHome',
    price: 6.49,
  },
  {
    id: 'cl-2',
    name: 'Microfiber Cloth & Sponge Set',
    category: 'Cleaning supplies',
    categoryId: 'cleaning-supplies',
    subtitle: 'Reusable · 3-piece kit',
    image: '/images/cat-cleaning-supplies.jpg',
    brand: 'ClearHome',
    price: 7.99,
  },
  {
    id: 'pet-1',
    name: 'Balanced Chicken Dog Kibble',
    category: 'Pet supplies',
    categoryId: 'pet-supplies',
    subtitle: 'Adult formula · 2kg bag',
    image: '/images/cat-pet-supplies.jpg',
    brand: 'HappyPaws',
    price: 19.99,
  },
  {
    id: 'pet-2',
    name: 'Braided Cotton Rope Toy',
    category: 'Pet supplies',
    categoryId: 'pet-supplies',
    subtitle: 'Durable chew · Medium',
    image: '/images/cat-pet-supplies.jpg',
    brand: 'HappyPaws',
    price: 8.99,
  },
];

export function filterProducts(query: string, categoryId?: string | null): Product[] {
  const normalized = query.trim().toLowerCase();

  return PRODUCTS.filter((product) => {
    const matchesCategory = categoryId ? product.categoryId === categoryId : true;
    if (!normalized) {
      return matchesCategory;
    }
    const matchesQuery =
      product.name.toLowerCase().includes(normalized) ||
      product.category.toLowerCase().includes(normalized) ||
      product.subtitle.toLowerCase().includes(normalized) ||
      product.brand.toLowerCase().includes(normalized);
    return matchesCategory && matchesQuery;
  });
}
