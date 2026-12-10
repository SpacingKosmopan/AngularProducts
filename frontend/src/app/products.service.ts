import { Injectable, signal, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, tap } from 'rxjs';
import { Product } from './ProductType';

export interface OrderRequest {
  firstName: string;
  lastName: string;
  address: string;
  postalCode: string;
  city: string;
  email: string;
  date: string;
  cart: { productId: number; quantity: number }[];
  paymentMethod: PaymentMethod;
}

export interface Order extends OrderRequest {
  id: number;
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

  getOrders(): Observable<Order[]> {
    return this.http.get<Order[]>(`${this.baseUrl}/orders`);
  }

  placeOrder(data: OrderRequest): Observable<Order> {
    return this.http.post<Order>(`${this.baseUrl}/orders`, data).pipe(
      tap(() => this.cart.set([])),
    );
  }

  getOrder(id: number): Observable<Order> {
    return this.http.get<Order>(`${this.baseUrl}/orders/${id}`);
  }
}
