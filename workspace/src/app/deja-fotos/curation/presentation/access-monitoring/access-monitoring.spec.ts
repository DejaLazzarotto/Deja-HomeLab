import {
  ComponentFixture,
  TestBed,
} from '@angular/core/testing';

import { provideHttpClient } from '@angular/common/http';

import {
  HttpTestingController,
  provideHttpClientTesting,
} from '@angular/common/http/testing';

import { AccessMonitoringComponent } from './access-monitoring';

describe('AccessMonitoringComponent', () => {
  let fixture: ComponentFixture<AccessMonitoringComponent>;
  let component: AccessMonitoringComponent;
  let http: HttpTestingController;

  const endpoint = '/api/fotos/accesses';

  const summary = {
    period_start: '2026-11-04T00:00:00Z',
    period_end: '2026-12-03T23:59:59Z',
    total_users: 2,
    recently_active_users: 1,
    total_events: 100,
    app_opens: 10,
    logins: 5,
    photos_viewed: 60,
    videos_played: 10,
    albums_viewed: 5,
    people_viewed: 5,
    users: [
      {
        user_id: 'user-1',
        user_name: 'Usuario de teste 1',
        first_access: '2026-11-04T12:00:00Z',
        last_access: '2026-12-03T22:00:00Z',
        total_events: 70,
        app_opens: 7,
        logins: 3,
        photos_viewed: 42,
        videos_played: 7,
        albums_viewed: 4,
        people_viewed: 4,
        recently_active: true,
      },
      {
        user_id: 'user-2',
        user_name: 'Usuario de teste 2',
        first_access: '2026-11-05T12:00:00Z',
        last_access: '2026-12-02T20:00:00Z',
        total_events: 30,
        app_opens: 3,
        logins: 2,
        photos_viewed: 18,
        videos_played: 3,
        albums_viewed: 1,
        people_viewed: 1,
        recently_active: false,
      },
    ],
    daily_activity: [
      {
        date: '2026-12-02',
        total_events: 40,
        active_users: 2,
        app_opens: 4,
      },
      {
        date: '2026-12-03',
        total_events: 60,
        active_users: 1,
        app_opens: 6,
      },
    ],
  };

  const eventPage = {
    items: [
      {
        id: 'event-1',
        user_id: 'user-1',
        user_name: 'Usuario de teste 1',
        event_type: 'photo_view',
        resource_id: 'media-1',
        resource_name: 'foto-teste.jpg',
        device_type: 'mobile',
        created_at: '2026-12-03T22:00:00Z',
      },
    ],
    page: 1,
    page_size: 25,
    total: 100,
    total_pages: 4,
  };

  beforeEach(() => {
    TestBed.configureTestingModule({
      imports: [AccessMonitoringComponent],
      providers: [
        provideHttpClient(),
        provideHttpClientTesting(),
      ],
    });

    fixture = TestBed.createComponent(
      AccessMonitoringComponent,
    );

    component = fixture.componentInstance;
    http = TestBed.inject(HttpTestingController);

    fixture.componentRef.setInput(
      'environmentId',
      'environment-test',
    );
  });

  afterEach(() => {
    http.verify();
  });

  async function initialize(): Promise<void> {
    fixture.detectChanges();

    http.expectOne(
      request => request.url === `${endpoint}/summary`,
    ).flush(summary);

    http.expectOne(
      request => request.url === `${endpoint}/events`,
    ).flush(eventPage);

    await fixture.whenStable();

    fixture.detectChanges();
  }

  it('should request the last 30 days by default', async () => {
    fixture.detectChanges();

    const request = http.expectOne(
      item => item.url === `${endpoint}/summary`,
    );

    expect(request.request.params.get('days')).toBe('30');

    expect(
      request.request.params.get('environment_id'),
    ).toBe('environment-test');

    request.flush(summary);

    http.expectOne(
      item => item.url === `${endpoint}/events`,
    ).flush(eventPage);

    await fixture.whenStable();

    expect(component.summary()?.total_events).toBe(100);
  });

  it('should calculate the eight indicators', async () => {
    await initialize();

    expect(component.indicators().length).toBe(8);

    expect(
      component.indicators().map(item => item.value),
    ).toEqual([2, 1, 10, 60, 10, 5, 5, 100]);
  });

  it('should calculate the daily chart scale', async () => {
    await initialize();

    expect(component.maxDailyActivity()).toBe(60);

    expect(component.dailyPercentage(60)).toBe(100);

    expect(component.dailyPercentage(30)).toBe(50);
  });

  it('should calculate activity distribution', async () => {
    await initialize();

    const distribution = component.activityDistribution();

    expect(
      distribution.reduce(
        (total, item) => total + item.value,
        0,
      ),
    ).toBe(100);

    expect(
      distribution.find(item => item.label === 'Fotos')
        ?.percentage,
    ).toBe(60);

    expect(component.distributionGradient())
      .toContain('conic-gradient');
  });

  it('should calculate user ranking', async () => {
    await initialize();

    expect(component.rankedUsers()[0].user_id)
      .toBe('user-1');

    expect(component.maxUserActivity()).toBe(70);

    expect(component.userPercentage(70)).toBe(100);
  });

  it('should identify users with recent activity', async () => {
    await initialize();

    expect(component.recentUsers().length).toBe(1);

    expect(component.recentUsers()[0].user_id)
      .toBe('user-1');
  });

  it('should filter history by user', async () => {
    await initialize();

    component.filterUser('user-1');

    const request = http.expectOne(
      item => item.url === `${endpoint}/events`,
    );

    expect(request.request.params.get('user_id'))
      .toBe('user-1');

    expect(request.request.params.get('page'))
      .toBe('1');

    request.flush(eventPage);

    await fixture.whenStable();
  });

  it('should filter history by event type', async () => {
    await initialize();

    component.filterEvent('photo_view');

    const request = http.expectOne(
      item => item.url === `${endpoint}/events`,
    );

    expect(request.request.params.get('event_type'))
      .toBe('photo_view');

    request.flush(eventPage);

    await fixture.whenStable();
  });

  it('should paginate history', async () => {
    await initialize();

    component.changePage(2);

    const request = http.expectOne(
      item => item.url === `${endpoint}/events`,
    );

    expect(request.request.params.get('page'))
      .toBe('2');

    request.flush({
      ...eventPage,
      page: 2,
    });

    await fixture.whenStable();

    expect(component.page()).toBe(2);
  });

  it('should reject invalid page numbers', async () => {
    await initialize();

    component.changePage(0);
    component.changePage(5);

    http.expectNone(
      item => item.url === `${endpoint}/events`,
    );

    expect(component.page()).toBe(1);
  });

  it('should reload data when the period changes', async () => {
    await initialize();

    component.changePeriod(7);

    fixture.detectChanges();

    const request = http.expectOne(
      item => item.url === `${endpoint}/summary`,
    );

    expect(request.request.params.get('days'))
      .toBe('7');

    request.flush(summary);

    http.expectOne(
      item => item.url === `${endpoint}/events`,
    ).flush(eventPage);

    await fixture.whenStable();

    expect(component.days()).toBe(7);
  });

  it('should reload data when the environment changes', async () => {
    await initialize();

    fixture.componentRef.setInput(
      'environmentId',
      'another-environment',
    );

    fixture.detectChanges();

    const summaryRequest = http.expectOne(
      item => item.url === `${endpoint}/summary`,
    );

    const historyRequest = http.expectOne(
      item => item.url === `${endpoint}/events`,
    );

    expect(
      summaryRequest.request.params.get('environment_id'),
    ).toBe('another-environment');

    expect(
      historyRequest.request.params.get('environment_id'),
    ).toBe('another-environment');

    summaryRequest.flush(summary);
    historyRequest.flush(eventPage);

    await fixture.whenStable();
  });

  it('should handle API failures', async () => {
    fixture.detectChanges();

    http.expectOne(
      item => item.url === `${endpoint}/summary`,
    ).flush(null, {
      status: 500,
      statusText: 'Internal Server Error',
    });

    http.expectOne(
      item => item.url === `${endpoint}/events`,
    ).flush(null, {
      status: 500,
      statusText: 'Internal Server Error',
    });

    await fixture.whenStable();

    expect(component.summaryError()).not.toBeNull();
    expect(component.historyError()).not.toBeNull();
    expect(component.summaryLoading()).toBe(false);
    expect(component.historyLoading()).toBe(false);
  });

  it('should render all three charts', async () => {
    await initialize();

    const element = fixture.nativeElement as HTMLElement;

    expect(element.querySelector('.daily-chart'))
      .not.toBeNull();

    expect(element.querySelector('.donut-chart'))
      .not.toBeNull();

    expect(element.querySelector('.ranking-chart'))
      .not.toBeNull();

    expect(
      element.querySelectorAll('.indicator-card').length,
    ).toBe(8);
  });

  it('should normalize timestamps to UTC', () => {
    expect(component.utcDate('2026-12-03T22:00:00'))
      .toBe('2026-12-03T22:00:00Z');

    expect(component.utcDate('2026-12-03T22:00:00Z'))
      .toBe('2026-12-03T22:00:00Z');
  });
});
