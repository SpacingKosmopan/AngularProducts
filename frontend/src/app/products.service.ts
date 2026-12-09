import { Injectable, signal, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Product } from './ProductType';

export interface Order {
  customer: string;
  adress: string;
  phone: string;
  email: string;
  date: string;
  cart: { data: Product; amount: number }[];
  paymentMetod: PaymentMethod;
}

export interface Review {
  id: number;
  value: number;
  content: string;
}

export interface CartProduct {
  idInCart: number;
  data: Product;
  amount: number;
}

export enum PaymentMethod {
  BLIK = 'blik',
  BANK_ACCOUNT = 'bank_account',
  ON_DELIVERY = 'on_delivery', // default
}

export enum PaymentMethodPolish {
  BLIK = 'Płatność BLIK',
  BANK_ACCOUNT = 'Płatność kartą',
  ON_DELIVERY = 'Płatność za pobraniem',
}

@Injectable({ providedIn: 'root' })
export class ProductService {
  http = inject(HttpClient);
  baseUrl = 'http://localhost:8000';

  products = [];

  getProducts(): Observable<Product[]> {
    return this.http.get<Product[]>(`${this.baseUrl}/products`);
  }

  getProduct(id: number): Observable<Product> {
    return this.http.get<Product>(`${this.baseUrl}/products/${id}`);
  }

  cart = signal<CartProduct[]>([]);

  getCart(): CartProduct[] {
    return this.cart();
  }

  nextId = 0;

  addProduct(product: Product) {
    this.cart.update((cart) => {
      const existing = cart.find((item) => item.data.id === product.id);

      if (existing) {
        return cart.map((item) =>
          item.data.id === product.id ? { ...item, amount: item.amount + 1 } : item,
        );
      }

      return [
        ...cart,
        {
          data: product,
          idInCart: this.nextId++,
          amount: 1,
        },
      ];
    });
  }

  removeProduct(productId: number) {
    const existing = this.cart().find((item) => item.data.id === productId);

    if (!existing) return;

    if (
      existing.amount === 1 &&
      !window.confirm('Czy na pewno chcesz usunąć dany produkt z koszyka?')
    ) {
      return;
    }

    this.cart.update((cart) =>
      existing.amount === 1
        ? cart.filter((item) => item.data.id !== productId)
        : cart.map((item) =>
            item.data.id === productId ? { ...item, amount: item.amount - 1 } : item,
          ),
    );
  }

  placedOrders: { id: number; data: Order }[] = [];

  nextOrderId = 0;

  getOrders() {
    return this.placedOrders;
  }

  placeOrder(data: Order) {
    this.placedOrders.push({ id: this.nextOrderId, data: data });
    this.nextOrderId++;
    this.cart.set([]);
    return this.nextOrderId - 1;
  }

  getOrder(id: number) {
    console.log({ order: this.placedOrders[id] });
    return this.placedOrders[id];
  }
}
