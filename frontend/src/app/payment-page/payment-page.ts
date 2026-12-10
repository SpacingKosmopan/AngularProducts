import { Component, inject, OnInit } from '@angular/core';
import { ActivatedRoute } from '@angular/router';
import { MatSnackBar } from '@angular/material/snack-bar';
import { Order, ProductService } from '../products.service';
import { Product } from '../ProductType';
import { MatListModule } from '@angular/material/list';
import { RouterLink, Router } from '@angular/router';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';

@Component({
  imports: [MatListModule, RouterLink, MatButtonModule, MatIconModule],
  selector: 'app-payment-page',
  styleUrl: './payment-page.scss',
  templateUrl: './payment-page.html',
})
export class PaymentPage implements OnInit {
  route = inject(ActivatedRoute);
  productsService = inject(ProductService);
  router = inject(Router);
  snackBar = inject(MatSnackBar);

  order?: Order;
  products: Product[] = [];

  ngOnInit() {
    const orderIdString = this.route.snapshot.queryParamMap.get('order-id');
    const orderId = orderIdString ? Number(orderIdString) : NaN;

    if (!Number.isInteger(orderId) || orderId < 0) {
      this.router.navigate(['/products']);
      return;
    }

    this.productsService.getOrder(orderId).subscribe({
      next: (order) => {
        this.order = order;
      },
      error: () => this.router.navigate(['/products']),
    });

    this.productsService.getProducts().subscribe({
      next: (products) => {
        this.products = products;
      },
      error: () => {
        this.snackBar.open('Nie udało się pobrać szczegółów produktów.', 'OK', {
          duration: 5000,
          horizontalPosition: 'right',
          verticalPosition: 'bottom',
        });
      },
    });
  }

  getProduct(id: number): Product | undefined {
    return this.products.find((product) => product.id === id);
  }
}
