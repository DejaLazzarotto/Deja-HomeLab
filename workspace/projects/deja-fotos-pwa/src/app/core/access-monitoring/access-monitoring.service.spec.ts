import { signal } from '@angular/core';
import { TestBed } from '@angular/core/testing';
import { provideHttpClient } from '@angular/common/http';

import {
  HttpTestingController,
  provideHttpClientTesting,
} from '@angular/common/http/testing';

import { AuthenticationService } from '../authentication/authentication.service';
import { AccessMonitoringService } from './access-monitoring.service';

describe('AccessMonitoringService', () => {
  let service: AccessMonitoringService;
  let http: HttpTestingController;

  const endpoint = '/api/fotos/accesses/events';
  const noticeKey = 'vivaro.access-notice.2.test-user';
  const anotherNoticeKey = 'vivaro.access-notice.2.another-user';

  const user = signal<{ id: string } | null>(null);
  const allowed = signal(true);

  let token: string | null;

  beforeEach(() => {
    localStorage.removeItem(noticeKey);
    localStorage.removeItem(anotherNoticeKey);

    user.set({ id: 'test-user' });
    allowed.set(true);
    token = 'test-token';

    TestBed.configureTestingModule({
      providers: [
        provideHttpClient(),
        provideHttpClientTesting(),
        {
          provide: AuthenticationService,
          useValue: {
            user,
            canAccessFotos: allowed,
            getAccessToken: () => token,
          },
        },
      ],
    });

    service = TestBed.inject(AccessMonitoringService);
    http = TestBed.inject(HttpTestingController);
  });

  afterEach(() => {
    http.verify();
    localStorage.removeItem(noticeKey);
    localStorage.removeItem(anotherNoticeKey);
  });

  function completeEvent(): void {
    http.expectOne(endpoint).flush(null, {
      status: 204,
      statusText: 'No Content',
    });
  }

  it('should enable monitoring automatically for authorized users', () => {
    expect(service.monitoringEnabled()).toBe(true);
    expect(service.hasAcknowledgedNotice()).toBe(false);
  });

  it('should send events before notice acknowledgement', () => {
    expect(service.hasAcknowledgedNotice()).toBe(false);

    service.record('app_open');

    completeEvent();
  });

  it('should acknowledge notice without changing monitoring status', () => {
    expect(service.monitoringEnabled()).toBe(true);
    expect(service.acknowledgeNotice()).toBe(true);
    expect(service.hasAcknowledgedNotice()).toBe(true);
    expect(service.monitoringEnabled()).toBe(true);
  });

  it('should send authenticated login events automatically', () => {
    service.record('login');

    const request = http.expectOne(endpoint);

    expect(request.request.method).toBe('POST');

    expect(request.request.headers.get('Authorization'))
      .toBe('Bearer test-token');

    expect(request.request.body).toEqual({
      event_type: 'login',
    });

    request.flush(null, {
      status: 204,
      statusText: 'No Content',
    });
  });

  it('should include the selected resource identifier', () => {
    const resourceId = '12345678-1234-1234-1234-123456789012';

    service.record('photo_view', resourceId);

    const request = http.expectOne(endpoint);

    expect(request.request.body).toEqual({
      event_type: 'photo_view',
      resource_id: resourceId,
    });

    request.flush(null, {
      status: 204,
      statusText: 'No Content',
    });
  });

  it('should not send events without an access token', () => {
    token = null;

    service.record('app_open');

    http.expectNone(endpoint);
  });

  it('should not send events without Fotos access', () => {
    allowed.set(false);

    expect(service.monitoringEnabled()).toBe(false);

    service.record('app_open');

    http.expectNone(endpoint);
  });

  it('should continue monitoring after notice storage is removed', () => {
    service.acknowledgeNotice();

    localStorage.removeItem(noticeKey);

    expect(service.hasAcknowledgedNotice()).toBe(false);
    expect(service.monitoringEnabled()).toBe(true);

    service.record('app_open');

    completeEvent();
  });

  it('should keep notice acknowledgement isolated by user', () => {
    service.acknowledgeNotice();

    user.set({ id: 'another-user' });

    expect(service.hasAcknowledgedNotice()).toBe(false);
    expect(service.monitoringEnabled()).toBe(true);

    service.record('app_open');

    completeEvent();
  });

  it('should not send events after logout', () => {
    user.set(null);

    expect(service.monitoringEnabled()).toBe(false);

    service.record('app_open');

    http.expectNone(endpoint);
  });

  it('should tolerate server errors', () => {
    service.record('app_open');

    const request = http.expectOne(endpoint);

    request.flush('Error', {
      status: 500,
      statusText: 'Internal Server Error',
    });

    expect(service.monitoringEnabled()).toBe(true);
  });

  it('should tolerate unauthorized monitoring responses', () => {
    service.record('app_open');

    const request = http.expectOne(endpoint);

    request.flush(null, {
      status: 401,
      statusText: 'Unauthorized',
    });

    expect(user()).toEqual({ id: 'test-user' });
  });
});
