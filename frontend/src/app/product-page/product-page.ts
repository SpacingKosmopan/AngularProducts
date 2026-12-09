import { Component, inject, computed } from '@angular/core';
import { ActivatedRoute } from '@angular/router';
import { ProductService } from '../products.service';
import { MatCardModule } from '@angular/material/card';
import { MatButtonModule } from '@angular/material/button';
import { MatSnackBar } from '@angular/material/snack-bar';
import { MatIconModule } from '@angular/material/icon';
import { MatListModule } from '@angular/material/list';
import { toSignal } from '@angular/core/rxjs-interop';
import { of, switchMap } from 'rxjs';

import { NgxImageZoomModule } from 'ngx-image-zoom';

@Component({
  selector: 'app-product-page',
  imports: [MatCardModule, MatButtonModule, MatIconModule, MatListModule, NgxImageZoomModule],
  styleUrl: './product-page.scss',
  templateUrl: './product-page.html',
})
export class ProductPage {
  route = inject(ActivatedRoute);
  productsService = inject(ProductService);
  snackBar = inject(MatSnackBar);

  zoomed = false;

  product = toSignal(
    this.route.queryParamMap.pipe(
      switchMap((params) => {
        const id = params.get('product_id');
        return id ? this.productsService.getProduct(Number(id)) : of(undefined);
      }),
    ),
  );

  avgReview = computed(() => {
    const reviews = this.product()?.reviews;
    if (!reviews || reviews.length === 0) return 0;
    const sum = reviews.reduce((acc, r) => acc + r.value, 0);
    return (sum / reviews.length).toFixed(1);
  });

  addThisToCart() {
    let prod = this.product();
    if (prod === undefined) {
      this.snackBar.open('Ta czynność się nie powiodła', 'OK', {
        duration: 2000,
        horizontalPosition: 'right',
        verticalPosition: 'bottom',
      });
      return;
    }
    this.productsService.addProduct(prod);

    this.snackBar.open('Dodano do koszyka', '', {
      duration: 2000,
      horizontalPosition: 'right',
      verticalPosition: 'bottom',
    });
  }
}
