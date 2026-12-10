import { ComponentFixture, TestBed } from '@angular/core/testing';
import { ActivatedRoute, Router } from '@angular/router';
import { MatSnackBar } from '@angular/material/snack-bar';
import { PaymentPage } from './payment-page';
import { ProductService } from '../products.service';
import { Order } from '../products.service';
import { of } from 'rxjs';

import { PaymentMethod } from '../products.service';

describe('PaymentPage', () => {
  let component: PaymentPage;
  let fixture: ComponentFixture<PaymentPage>;

  const mockOrder: Order = {
    id: 1,
    firstName: 'Test',
    lastName: 'User',
    address: 'Test St.',
    postalCode: '00-000',
    city: 'Test City',
    email: 'test@test.com',
    date: '2025-01-01',
    cart: [],
    paymentMethod: PaymentMethod.ON_DELIVERY,
  };

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [PaymentPage],
      providers: [
        {
          provide: ActivatedRoute,
          useValue: {
            snapshot: { queryParamMap: { get: () => '1' } },
          },
        },
        {
          provide: Router,
          useValue: { navigate: vi.fn() },
        },
        {
          provide: ProductService,
          useValue: { getOrder: () => of(mockOrder), getProducts: () => of([]) },
        },
        {
          provide: MatSnackBar,
          useValue: { open: vi.fn() },
        },
      ],
    }).compileComponents();

    fixture = TestBed.createComponent(PaymentPage);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
