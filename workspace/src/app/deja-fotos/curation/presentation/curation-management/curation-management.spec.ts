import { provideHttpClient } from '@angular/common/http';
import { provideHttpClientTesting, HttpTestingController } from '@angular/common/http/testing';
import { ComponentFixture, TestBed } from '@angular/core/testing';
import { provideRouter } from '@angular/router';
import { vi } from 'vitest';

import { CurationManagementComponent } from './curation-management';

describe('CurationManagementComponent', () => {
  let fixture: ComponentFixture<CurationManagementComponent>;
  let component: CurationManagementComponent;
  let http: HttpTestingController;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [CurationManagementComponent],
      providers: [
        provideHttpClient(),
        provideHttpClientTesting(),
        provideRouter([]),
      ],
    }).compileComponents();
    fixture = TestBed.createComponent(CurationManagementComponent);
    component = fixture.componentInstance;
    http = TestBed.inject(HttpTestingController);
    fixture.detectChanges();
  });

  afterEach(() => http.verify());

  const originalFace = {
    id: 'face-wrong',
    x: 0.1, y: 0.1, width: 0.2, height: 0.2,
    origin: 'manual' as const,
    status: 'confirmed' as const,
    person_id: 'person-wrong',
    confidence: null,
  };

  const unknownFace = {
    ...originalFace,
    id: 'face-unknown',
    x: 0.4,
    status: 'unknown' as const,
    person_id: null,
  };

  const preservedFace = {
    ...originalFace,
    id: 'face-preserved',
    x: 0.7,
    person_id: 'person-other',
  };

  const originalFaces = [
    originalFace,
    unknownFace,
    preservedFace,
  ];

  function preparePhotographCorrection(): void {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();

    component.activeTab.set('people');
    component.personFilter.set('person-wrong');

    component.selectedMedia.set({
      id: 'media-correction',
      original_name: 'grupo.jpg',
      media_type: 'image',
      original_date: null,
    });

    component.people.set([
      { id: 'person-wrong', name: 'Original', avatar_content_type: null },
      { id: 'person-correct', name: 'Correta', avatar_content_type: null },
      { id: 'person-other', name: 'Outra', avatar_content_type: null },
      { id: 'person-new', name: 'Nova', avatar_content_type: null },
    ]);

    component.faces.set([...originalFaces]);
    component.faceTotal.set(originalFaces.length);

    component.correctionReference.set({
      id: 'reference-wrong',
      face_id: originalFace.id,
      media_id: 'media-correction',
      person_id: 'person-wrong',
    });

    component.correctionOpen.set(true);
    component.correctionRemoveMediaLink.set(true);
    component.selectedFaceId.set(originalFace.id);
    component.chosenPersonId.set(originalFace.person_id);

    const internal = component as unknown as {
      captureCorrectionState(): unknown;
      correctionOriginal: unknown;
    };

    internal.correctionOriginal =
      internal.captureCorrectionState();
  }

  function prepareAuditCorrection(): void {
    preparePhotographCorrection();

    fixture.componentRef.setInput(
      'auditMediaId', 'media-correction'
    );

    component.correctionReference.set(null);
    component.correctionRemoveMediaLink.set(false);

    fixture.detectChanges();
  }

  function prepareAvatarCorrection(): void {
    preparePhotographCorrection();

    component.activeTab.set('avatars');
    component.correctionReference.set(null);

    component.selectedAvatarPersonId.set('person-wrong');

    component.avatarFaces.set([
      {
        id: originalFace.id,
        media_id: 'media-correction',
        x: originalFace.x,
        y: originalFace.y,
        width: originalFace.width,
        height: originalFace.height,
      },
    ]);

    component.avatarFacePage.set(1);
    component.avatarFaceTotal.set(1);

    component.correctionAvatar.set({
      face_id: originalFace.id,
      media_id: 'media-correction',
      person_id: 'person-wrong',
    });

    component.correctionRemoveMediaLink.set(true);

    fixture.detectChanges();
  }

  it('opens the original photograph from an avatar face', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();

    component.activeTab.set('avatars');
    component.selectedAvatarPersonId.set('person-wrong');

    const media = {
      id: 'media-correction',
      original_name: 'grupo.jpg',
      media_type: 'image' as const,
      original_date: null,
    };

    const avatarFace = {
      id: originalFace.id,
      media_id: media.id,
      x: originalFace.x,
      y: originalFace.y,
      width: originalFace.width,
      height: originalFace.height,
    };

    component.avatarFaces.set([avatarFace]);
    component.avatarFacePage.set(1);
    component.avatarFaceTotal.set(1);

    const createUrl = vi.spyOn(URL, 'createObjectURL')
      .mockReturnValue('blob:avatar-correction-preview');

    try {
      const opening = component.openAvatarCorrection(avatarFace);

      expect(component.correctionOpen()).toBe(true);
      expect(component.correctionLoading()).toBe(true);

      http.expectOne('/api/fotos/media/media-correction')
        .flush(media);

      await Promise.resolve();

      http.expectOne('/api/fotos/media/media-correction/preview')
        .flush(new Blob(['photo'], { type: 'image/webp' }));

      http.expectOne(
        '/api/fotos/curation/media/media-correction/faces?page=1&page_size=50',
      ).flush({
        items: originalFaces,
        page: 1,
        total: originalFaces.length,
        total_pages: 1,
      });

      http.expectOne('/api/fotos/media/media-correction')
        .flush({
          ...media,
          rotation_degrees: 0,
          album_id: 'album-original',
        });

      await opening;

      expect(component.correctionOpen()).toBe(true);
      expect(component.correctionLoading()).toBe(false);
      expect(component.correctionReference()).toBeNull();

      expect(component.correctionAvatar()).toEqual({
        face_id: originalFace.id,
        media_id: media.id,
        person_id: 'person-wrong',
      });

      expect(component.selectedMedia()?.id).toBe(media.id);

      expect(component.imageUrl())
        .toBe('blob:avatar-correction-preview');

      expect(component.faces()).toEqual(originalFaces);

      expect(component.selectedFaceId())
        .toBe(originalFace.id);

      expect(component.chosenPersonId())
        .toBe('person-wrong');

      expect(component.correctionCanUndo()).toBe(false);
      expect(component.error()).toBeNull();

      http.expectNone(req => req.method !== 'GET');

    } finally {
      createUrl.mockRestore();
    }
  });

  it('keeps avatar correction open when saving fails', async () => {
    prepareAvatarCorrection();

    component.chosenPersonId.set('person-correct');

    await component.saveDrawing();

    const closing = component.closeReferenceCorrection();

    const request = http.expectOne(
      '/api/fotos/curation/people/person-wrong/faces/face-wrong/photograph-correction',
    );

    expect(request.request.method).toBe('POST');

    request.flush(
      { detail: 'Falha simulada.' },
      { status: 500, statusText: 'Internal Server Error' },
    );

    await closing;

    expect(component.correctionOpen()).toBe(true);
    expect(component.correctionAvatar()).not.toBeNull();
    expect(component.busy()).toBe(false);
    expect(component.error()).toBeTruthy();

    expect(component.selectedFace()?.person_id)
      .toBe('person-correct');

    expect(component.avatarFaceTotal()).toBe(1);
    expect(component.avatarFaces()[0].id)
      .toBe(originalFace.id);

    expect(component.correctionCanUndo()).toBe(true);

    component.undoCorrection();

    expect(component.faces()).toEqual(originalFaces);

    expect(component.selectedFace()?.person_id)
      .toBe('person-wrong');

    http.expectNone(() => true);
  });

  it('commits avatar face correction without a reference', async () => {
    prepareAvatarCorrection();

    const loadReferences = vi.spyOn(
      component, 'loadReferences'
    ).mockResolvedValue(undefined);

    try {
      component.chosenPersonId.set('person-correct');

      await component.saveDrawing();

      expect(component.selectedFace()?.person_id)
        .toBe('person-correct');

      expect(component.correctionCanUndo()).toBe(true);

      http.expectNone(() => true);

      const closing = component.closeReferenceCorrection();

      const request = http.expectOne(
        '/api/fotos/curation/people/person-wrong/faces/face-wrong/photograph-correction',
      );

      expect(request.request.method).toBe('POST');

      expect(request.request.body).toEqual({
        remove_media_link: true,
        removed_face_ids: [],
        identifications: [
          {
            face_id: originalFace.id,
            person_id: 'person-correct',
          },
        ],
        new_faces: [],
        teach_face_ids: [],
      });

      request.flush(null, {
        status: 204,
        statusText: 'No Content',
      });

      await Promise.resolve();

      const refreshed = http.expectOne(
        '/api/fotos/people/person-wrong/avatar/faces?page=1&page_size=50',
      );

      expect(refreshed.request.method).toBe('GET');

      refreshed.flush({
        items: [],
        page: 1,
        total: 0,
        total_pages: 0,
      });

      await closing;

      http.expectOne('/api/fotos/curation/summary')
        .flush({ pending: 0, unknown: 0 });

      expect(component.avatarFaces()).toEqual([]);
      expect(component.avatarFaceTotal()).toBe(0);
      expect(component.avatarFacePage()).toBe(1);

      expect(component.selectedAvatarPersonId())
        .toBe('person-wrong');

      expect(component.activeTab()).toBe('avatars');
      expect(component.correctionAvatar()).toBeNull();
      expect(component.correctionOpen()).toBe(false);
      expect(component.busy()).toBe(false);

      expect(loadReferences).toHaveBeenCalled();

    } finally {
      loadReferences.mockRestore();
    }
  });

  it('cancels avatar face correction without writing changes', async () => {
    prepareAvatarCorrection();

    component.chosenPersonId.set('person-correct');

    await component.saveDrawing();

    expect(component.correctionCanUndo()).toBe(true);

    await component.cancelReferenceCorrection();

    expect(component.correctionAvatar()).toBeNull();
    expect(component.correctionOpen()).toBe(false);
    expect(component.avatarFaceTotal()).toBe(1);
    expect(component.avatarFaces()[0].id).toBe(originalFace.id);

    expect(component.selectedAvatarPersonId())
      .toBe('person-wrong');

    expect(component.activeTab()).toBe('avatars');

    http.expectNone(() => true);
  });

  it('commits audit face correction without a facial reference', async () => {
    prepareAuditCorrection();

    const closed = vi.fn();
    component.auditReviewClosed.subscribe(closed);

    component.selectFace(unknownFace);
    component.chosenPersonId.set('person-correct');

    await component.saveDrawing();
    await component.teach();

    component.selectFace(originalFace);
    await component.removeCorrectionFace();

    await drawCorrectionFace('person-new', 0.6);

    http.expectNone(() => true);

    const closing = component.closeReferenceCorrection();

    const request = http.expectOne(
      '/api/fotos/curation/media/media-correction/audit-correction',
    );

    expect(request.request.method).toBe('POST');
    expect(request.request.body).toEqual({
      remove_media_link: false,
      removed_face_ids: [originalFace.id],
      identifications: [{
        face_id: unknownFace.id,
        person_id: 'person-correct',
      }],
      new_faces: [{
        x: 0.6, y: 0.5, width: 0.2, height: 0.2,
        person_id: 'person-new',
        teach: false,
      }],
      teach_face_ids: [unknownFace.id],
    });

    request.flush(null, {
      status: 204,
      statusText: 'No Content',
    });

    await closing;

    expect(component.correctionOpen()).toBe(false);
    expect(closed).toHaveBeenCalledWith(true);

    http.expectNone(() => true);
  });

  it('cancels audit correction without writing changes', async () => {
    prepareAuditCorrection();

    const closed = vi.fn();
    component.auditReviewClosed.subscribe(closed);

    await component.removeCorrectionFace();
    component.undoCorrection();

    expect(component.faces()).toEqual(originalFaces);

    await component.removeCorrectionFace();
    await component.cancelReferenceCorrection();

    expect(component.correctionOpen()).toBe(false);
    expect(closed).toHaveBeenCalledWith(false);

    http.expectNone(() => true);
  });

  it('keeps the audit editor open when saving fails', async () => {
    prepareAuditCorrection();

    const closed = vi.fn();
    component.auditReviewClosed.subscribe(closed);

    await component.removeCorrectionFace();

    const closing = component.closeReferenceCorrection();

    http.expectOne(
      '/api/fotos/curation/media/media-correction/audit-correction',
    ).flush(
      { detail: 'Falha simulada.' },
      { status: 500, statusText: 'Internal Server Error' },
    );

    await closing;

    expect(component.correctionOpen()).toBe(true);
    expect(component.busy()).toBe(false);
    expect(component.error()).toBeTruthy();
    expect(component.faces()).toEqual([
      unknownFace, preservedFace,
    ]);
    expect(closed).not.toHaveBeenCalled();

    component.undoCorrection();

    expect(component.faces()).toEqual(originalFaces);

    http.expectNone(() => true);
  });

  async function drawCorrectionFace(
    personId: string,
    x: number,
  ): Promise<void> {
    component.toggleCorrectionDrawing();

    expect(component.drawing()).toBe(true);

    component.draft.set({
      x, y: 0.5, width: 0.2, height: 0.2,
    });

    component.chosenPersonId.set(personId);

    await component.saveDrawing();

    expect(component.drawing()).toBe(false);
    expect(component.draft()).toBeNull();
  }

  it('removes a selected face temporarily and restores it on undo', async () => {
    preparePhotographCorrection();

    await component.removeCorrectionFace();

    expect(component.faces()).toEqual([
      unknownFace,
      preservedFace,
    ]);
    expect(component.faceTotal()).toBe(2);
    expect(component.selectedFaceId()).toBeNull();
    expect(component.correctionCanUndo()).toBe(true);

    component.undoCorrection();

    expect(component.faces()).toEqual(originalFaces);
    expect(component.faceTotal()).toBe(3);
    expect(component.selectedFaceId()).toBe(originalFace.id);
    expect(component.correctionCanUndo()).toBe(false);

    http.expectNone(() => true);
  });

  it('allows removing another selected face without changing the original reference', async () => {
    preparePhotographCorrection();

    component.selectFace(preservedFace);
    await component.removeCorrectionFace();

    expect(component.faces()).toEqual([
      originalFace,
      unknownFace,
    ]);

    component.undoCorrection();

    expect(component.faces()).toEqual(originalFaces);

    http.expectNone(() => true);
  });

  it('identifies an existing unknown face and allows undo', async () => {
    preparePhotographCorrection();

    component.selectFace(unknownFace);
    component.chosenPersonId.set('person-correct');

    await component.saveDrawing();

    expect(component.selectedFace()).toEqual({
      ...unknownFace,
      person_id: 'person-correct',
      status: 'confirmed',
    });

    expect(component.faceTotal()).toBe(3);

    component.undoCorrection();

    expect(component.faces()).toEqual(originalFaces);

    http.expectNone(() => true);
  });

  it('preserves temporary operations when the transaction fails', async () => {
    preparePhotographCorrection();

    await component.removeCorrectionFace();

    const closing = component.closeReferenceCorrection();

    const request = http.expectOne(
      '/api/fotos/curation/references/reference-wrong/photograph-correction',
    );

    expect(request.request.method).toBe('POST');
    expect(request.request.body).toEqual({
      remove_media_link: true,
      removed_face_ids: [originalFace.id],
      identifications: [],
      new_faces: [],
      teach_face_ids: [],
    });

    request.flush(
      { detail: 'Falha simulada.' },
      { status: 500, statusText: 'Internal Server Error' },
    );

    await closing;

    expect(component.correctionOpen()).toBe(true);
    expect(component.busy()).toBe(false);
    expect(component.error()).toBeTruthy();
    expect(component.faces()).toEqual([
      unknownFace,
      preservedFace,
    ]);

    component.undoCorrection();

    expect(component.faces()).toEqual(originalFaces);

    http.expectNone(() => true);
  });

  it('creates and teaches multiple faces independently', async () => {
    preparePhotographCorrection();

    await drawCorrectionFace('person-correct', 0.1);

    const first = component.selectedFaceId()!;

    await component.teach();

    await drawCorrectionFace('person-new', 0.6);

    const second = component.selectedFaceId()!;

    expect(first).not.toBe(second);
    expect(component.faceTotal()).toBe(5);

    await component.teach();
    await component.teach();

    expect(component.correctionTaughtFaceIds()).toEqual([
      first,
      second,
    ]);

    component.undoCorrection();

    expect(component.correctionTaughtFaceIds()).toEqual([
      first,
    ]);

    component.undoCorrection();

    expect(component.faceTotal()).toBe(4);
    expect(component.drawing()).toBe(true);
    expect(component.draft()).not.toBeNull();

    http.expectNone(() => true);
  });

  it('cancels all temporary facial operations without writing to the API', async () => {
    preparePhotographCorrection();

    await component.removeCorrectionFace();

    component.selectFace(unknownFace);
    component.chosenPersonId.set('person-correct');

    await component.saveDrawing();
    await component.teach();

    await drawCorrectionFace('person-new', 0.6);

    await component.teach();

    component.setCorrectionRemoveMediaLink(false);

    await component.cancelReferenceCorrection();

    expect(component.correctionOpen()).toBe(false);
    expect(component.correctionHistory()).toEqual([]);
    expect(component.correctionTaughtFaceIds()).toEqual([]);
    expect(component.selectedMedia()).toBeNull();
    expect(component.activeTab()).toBe('people');
    expect(component.personFilter()).toBe('person-wrong');

    http.expectNone(() => true);
  });

  it('commits multiple facial operations in a single transaction', async () => {
    preparePhotographCorrection();

    await component.removeCorrectionFace();

    component.selectFace(unknownFace);
    component.chosenPersonId.set('person-correct');

    await component.saveDrawing();
    await component.teach();

    await drawCorrectionFace('person-new', 0.6);
    await component.teach();

    http.expectNone(() => true);

    const closing = component.closeReferenceCorrection();

    const request = http.expectOne(
      '/api/fotos/curation/references/reference-wrong/photograph-correction',
    );

    expect(request.request.method).toBe('POST');

    expect(request.request.body).toEqual({
      remove_media_link: true,
      removed_face_ids: [originalFace.id],
      identifications: [{
        face_id: unknownFace.id,
        person_id: 'person-correct',
      }],
      new_faces: [{
        x: 0.6,
        y: 0.5,
        width: 0.2,
        height: 0.2,
        person_id: 'person-new',
        teach: true,
      }],
      teach_face_ids: [unknownFace.id],
    });

    await component.cancelReferenceCorrection();
    await component.closeReferenceCorrection();

    expect(component.correctionOpen()).toBe(true);

    http.expectNone(() => true);

    request.flush(null, {
      status: 204,
      statusText: 'No Content',
    });

    await Promise.resolve();

    http.expectOne(
      '/api/fotos/curation/people/person-wrong/references?page=1&page_size=50',
    ).flush({
      items: [],
      page: 1,
      total: 0,
      total_pages: 0,
    });

    await closing;

    http.expectOne('/api/fotos/curation/summary')
      .flush({ pending: 0, unknown: 0 });

    expect(component.correctionOpen()).toBe(false);
    expect(component.correctionHistory()).toEqual([]);
    expect(component.correctionTaughtFaceIds()).toEqual([]);
    expect(component.activeTab()).toBe('people');
    expect(component.personFilter()).toBe('person-wrong');
    expect(component.busy()).toBe(false);

    http.expectNone(() => true);
  });

  it('opens the original photograph and selects the incorrect reference face', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();

    const media = {
      id: 'media-correction',
      original_name: 'grupo.jpg',
      media_type: 'image' as const,
      original_date: null,
    };

    const wrongFace = {
      id: 'face-wrong',
      x: 0.1, y: 0.1, width: 0.2, height: 0.2,
      origin: 'manual' as const,
      status: 'confirmed' as const,
      person_id: 'person-wrong',
      confidence: null,
    };

    const otherFace = {
      ...wrongFace,
      id: 'face-other',
      person_id: 'person-other',
      x: 0.5,
    };

    const reference = {
      id: 'reference-wrong',
      face_id: wrongFace.id,
      media_id: media.id,
      person_id: 'person-wrong',
    };

    const createUrl = vi.spyOn(URL, 'createObjectURL')
      .mockReturnValue('blob:correction-preview');

    try {
      const opening = component.openReferenceCorrection(reference);

      expect(component.correctionOpen()).toBe(true);
      expect(component.correctionLoading()).toBe(true);

      http.expectOne('/api/fotos/media/media-correction')
        .flush(media);

      await Promise.resolve();

      http.expectOne('/api/fotos/media/media-correction/preview')
        .flush(new Blob(['photo'], { type: 'image/webp' }));

      http.expectOne(
        '/api/fotos/curation/media/media-correction/faces?page=1&page_size=50',
      ).flush({
        items: [wrongFace, otherFace],
        page: 1,
        total: 2,
        total_pages: 1,
      });

      http.expectOne('/api/fotos/media/media-correction')
        .flush({
          ...media,
          rotation_degrees: 0,
          album_id: 'album-original',
        });

      await opening;

      expect(component.correctionOpen()).toBe(true);
      expect(component.correctionLoading()).toBe(false);
      expect(component.correctionRemoved()).toBe(false);
      expect(component.correctionReference()).toEqual(reference);
      expect(component.selectedMedia()?.id).toBe(media.id);
      expect(component.imageUrl()).toBe('blob:correction-preview');
      expect(component.faces()).toEqual([wrongFace, otherFace]);
      expect(component.selectedFaceId()).toBe(wrongFace.id);
      expect(component.faceTotal()).toBe(2);
      expect(component.error()).toBeNull();

      http.expectNone(req => req.method !== 'GET');
    } finally {
      createUrl.mockRestore();
    }
  });

  it('preserves loaded reference pages after closing correction', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();

    component.activeTab.set('people');
    component.personFilter.set('person-wrong');
    component.referencePage.set(2);
    component.referenceTotal.set(52);
    component.correctionOpen.set(true);
    component.correctionRemoved.set(true);

    component.selectedMedia.set({
      id: 'media-correction',
      original_name: 'grupo.jpg',
      media_type: 'image',
      original_date: null,
    });

    component.correctionReference.set({
      id: 'reference-wrong',
      face_id: 'face-wrong',
      media_id: 'media-correction',
      person_id: 'person-wrong',
    });


    const references = Array.from({ length: 51 }, (_, index) => ({
      id: `reference-${index + 1}`,
      face_id: `face-${index + 1}`,
      media_id: `media-${index + 1}`,
      person_id: 'person-wrong',
    }));

    const loadReferences = vi.spyOn(component, 'loadReferences')
      .mockImplementation(async (page = 1) => {
        component.referencePage.set(page);
        component.referenceTotal.set(references.length);

        const items = references.slice(
          (page - 1) * 50,
          page * 50,
        );

        component.references.set(
          page === 1
            ? items
            : [...component.references(), ...items],
        );
      });

    try {
      preparePhotographCorrection();
      await component.removeCorrectionFace();

      const closing = component.closeReferenceCorrection();

      const request = http.expectOne(
        '/api/fotos/curation/references/reference-wrong/photograph-correction',
      );

      expect(request.request.method).toBe('POST');

      request.flush(null, {
        status: 204,
        statusText: 'No Content',
      });

      await closing;

      http.expectOne('/api/fotos/curation/summary')
        .flush({ pending: 0, unknown: 0 });

      expect(loadReferences).toHaveBeenCalledTimes(2);
      expect(loadReferences).toHaveBeenNthCalledWith(1);
      expect(loadReferences).toHaveBeenNthCalledWith(2, 2);

      expect(component.referencePage()).toBe(2);
      expect(component.referenceTotal()).toBe(51);
      expect(component.references()).toEqual(references);
      expect(component.personFilter()).toBe('person-wrong');
      expect(component.activeTab()).toBe('people');
      expect(component.correctionOpen()).toBe(false);

      http.expectNone(req => req.method !== 'GET');
    } finally {
      loadReferences.mockRestore();
    }
  });

  it('clears previous avatar faces when selecting another person', async () => {
    component.selectedAvatarPersonId.set('person-a');
    component.avatarFaces.set([
      {
        id: 'face-a',
        media_id: 'media-a',
        x: 0.1,
        y: 0.1,
        width: 0.3,
        height: 0.3,
      },
    ]);
    component.avatarFacePage.set(1);
    component.avatarFaceTotal.set(1);

    const selecting = component.selectAvatarPerson('person-b');

    expect(component.selectedAvatarPersonId()).toBe('person-b');
    expect(component.avatarFaces()).toEqual([]);
    expect(component.avatarFacePage()).toBe(0);
    expect(component.avatarFaceTotal()).toBe(0);


    let facesRequest: ReturnType<HttpTestingController['expectOne']> | undefined;

    await vi.waitFor(() => {
      const pending = http.match(
        '/api/fotos/people/person-b/avatar/faces?page=1&page_size=50',
      );
      expect(pending.length).toBe(1);
      facesRequest = pending[0];
    });

    if (!facesRequest) {
      throw new Error('Requisição de rostos não encontrada.');
    }

    facesRequest.flush({
      items: [],
      page: 1,
      total: 0,
      total_pages: 0,
    });

    await selecting;
  });
  it('ignores avatar faces returned for a previously selected person', async () => {
    const selectingA = component.selectAvatarPerson('person-a');


    let facesA: ReturnType<HttpTestingController['expectOne']> | undefined;

    await vi.waitFor(() => {
      const requests = http.match(
        '/api/fotos/people/person-a/avatar/faces?page=1&page_size=50',
      );
      expect(requests.length).toBe(1);
      facesA = requests[0];
    });

    const selectingB = component.selectAvatarPerson('person-b');


    if (!facesA) {
      throw new Error('Requisição da pessoa A não encontrada.');
    }

    facesA.flush({
      items: [
        { id: 'face-a', media_id: 'media-a',
          x: 0.1, y: 0.1, width: 0.3, height: 0.3 },
      ],
      page: 1,
      total: 1,
      total_pages: 1,
    });

    await selectingA;

    let facesB: ReturnType<HttpTestingController['expectOne']> | undefined;

    await vi.waitFor(() => {
      const requests = http.match(
        '/api/fotos/people/person-b/avatar/faces?page=1&page_size=50',
      );
      expect(requests.length).toBe(1);
      facesB = requests[0];
    });

    if (!facesB) {
      throw new Error('Requisição da pessoa B não encontrada.');
    }

    facesB.flush({
      items: [
        { id: 'face-b', media_id: 'media-b',
          x: 0.2, y: 0.2, width: 0.4, height: 0.4 },
      ],
      page: 1,
      total: 1,
      total_pages: 1,
    });

    let previewB: ReturnType<HttpTestingController['expectOne']> | undefined;

    await vi.waitFor(() => {
      const requests = http.match(
        '/api/fotos/people/person-b/avatar/faces/face-b/preview',
      );
      expect(requests.length).toBe(1);
      previewB = requests[0];
    });

    if (!previewB) {
      throw new Error('Miniatura da pessoa B não encontrada.');
    }

    previewB.flush(new Blob(['imagem-b'], { type: 'image/webp' }));

    await selectingB;

    expect(component.selectedAvatarPersonId()).toBe('person-b');
    expect(component.avatarFaces().map(face => face.id)).toEqual(['face-b']);
    expect(component.avatarFaces().some(face => face.id === 'face-a')).toBe(false);
  });
  it('keeps the current avatar loading state when an old request finishes', async () => {
    const loadingA = component.selectAvatarPerson('person-a');


    let facesA: ReturnType<HttpTestingController['expectOne']> | undefined;

    await vi.waitFor(() => {
      const requests = http.match(
        '/api/fotos/people/person-a/avatar/faces?page=1&page_size=50',
      );
      expect(requests.length).toBe(1);
      facesA = requests[0];
    });

    const loadingB = component.selectAvatarPerson('person-b');


    let facesB: ReturnType<HttpTestingController['expectOne']> | undefined;

    await vi.waitFor(() => {
      const requests = http.match(
        '/api/fotos/people/person-b/avatar/faces?page=1&page_size=50',
      );
      expect(requests.length).toBe(1);
      facesB = requests[0];
    });

    expect(component.avatarFaceLoading()).toBe(true);

    if (!facesA || !facesB) {
      throw new Error('Requisições esperadas não encontradas.');
    }

    facesA.flush({ items: [], page: 1, total: 0, total_pages: 0 });
    await loadingA;

    expect(component.avatarFaceLoading()).toBe(true);
    expect(component.selectedAvatarPersonId()).toBe('person-b');

    facesB.flush({ items: [], page: 1, total: 0, total_pages: 0 });
    await loadingB;

    expect(component.avatarFaceLoading()).toBe(false);
  });
  it('shows live counters and the existing tabs without false empty claims', () => {
    expect(component.activeTab()).toBe('recognition');
    component.summary.set({ pending: 3, unknown: 2 });
    component.peopleTotal.set(1);
    fixture.detectChanges();
    const content = (fixture.nativeElement as HTMLElement).textContent ?? '';
    expect(content).toContain('3');
    expect(content).toContain('Pessoas cadastradas');
    component.selectTab('avatars');
    fixture.detectChanges();
    expect((fixture.nativeElement as HTMLElement).textContent).toContain(
      'não são usados automaticamente como referência para reconhecimento facial',
    );
  });

  it('saves a missing original date for an image', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();

    const media = {
      id: 'image-date-1',
      original_name: 'foto.jpg',
      media_type: 'image' as const,
      original_date: null,
    };
    component.selectedMedia.set(media);
    component.media.set([media]);
    component.mediaOriginalDate.set('2008-04-15');

    const saving = component.saveOriginalDate();
    const request = http.expectOne('/api/fotos/media/image-date-1/original-date');

    expect(request.request.method).toBe('PATCH');
    expect(request.request.body).toEqual({
      original_date: '2008-04-15T12:00:00Z',
    });

    request.flush({ ...media, original_date: '2008-04-15T12:00:00' });
    await saving;

    expect(component.selectedMedia()?.original_date).toBe('2008-04-15T12:00:00');
    expect(component.media()[0].original_date).toBe('2008-04-15T12:00:00');
    expect(component.mediaOriginalDate()).toBe('2008-04-15');
    expect(component.message()).toContain('salva');

    http.expectOne('/api/fotos/curation/summary')
      .flush({ pending: 0, unknown: 0 });
  });

  it('corrects an existing original date for a video', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();

    const media = {
      id: 'video-date-1',
      original_name: 'video.mp4',
      media_type: 'video' as const,
      original_date: '2007-01-01T12:00:00',
    };
    component.selectedMedia.set(media);
    component.media.set([media]);
    component.mediaOriginalDate.set('2008-04-15');

    const saving = component.saveOriginalDate();
    const request = http.expectOne('/api/fotos/media/video-date-1/original-date');

    expect(request.request.method).toBe('PATCH');
    expect(request.request.body).toEqual({
      original_date: '2008-04-15T12:00:00Z',
    });

    request.flush({ ...media, original_date: '2008-04-15T12:00:00' });
    await saving;

    expect(component.selectedMedia()?.original_date).toBe('2008-04-15T12:00:00');
    expect(component.media()[0].original_date).toBe('2008-04-15T12:00:00');
    expect(component.mediaOriginalDate()).toBe('2008-04-15');

    http.expectOne('/api/fotos/curation/summary')
      .flush({ pending: 0, unknown: 0 });
  });
  it('saves a manual box with normalized coordinates and a person ID', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();
    component.selectedMedia.set({ id: 'media-1', original_name: 'foto.jpg',
      media_type: 'image', original_date: null });
    component.draft.set({ x: 0.1, y: 0.2, width: 0.3, height: 0.4 });
    component.chosenPersonId.set('person-1');
    const saving = component.saveDrawing();
    const request = http.expectOne('/api/fotos/curation/media/media-1/faces');
    expect(request.request.method).toBe('POST');
    expect(request.request.body).toEqual({
      x: 0.1, y: 0.2, width: 0.3, height: 0.4, person_id: 'person-1',
    });
    request.flush({ id: 'face-1', x: 0.1, y: 0.2, width: 0.3, height: 0.4,
      status: 'confirmed', origin: 'manual', person_id: 'person-1', confidence: null });
    await saving;
    expect(component.faceTotal()).toBe(1);
    expect(component.selectedFaceId()).toBe('face-1');
    http.expectOne('/api/fotos/curation/summary').flush({ pending: 0, unknown: 0 });
  });

  it('creates a person beside the selected face and selects it for confirmation', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();
    component.environmentId.set('environment-1');
    component.newPersonName.set('  Maria Cardoso  ');
    const saving = component.createPerson();
    const request = http.expectOne('/api/fotos/people');
    expect(request.request.method).toBe('POST');
    expect(request.request.body).toEqual({ environment_id: 'environment-1', name: 'Maria Cardoso' });
    request.flush({ id: 'person-2', name: 'Maria Cardoso', avatar_content_type: null });
    await saving;
    expect(component.chosenPersonId()).toBe('person-2');
    expect(component.peopleTotal()).toBe(1);
    expect(component.people()[0].name).toBe('Maria Cardoso');
    http.expectOne(request => request.url === '/api/fotos/curation/summary').flush({ pending: 0, unknown: 0 });
  });

  it('draws a box in image coordinates even when dragged backwards', () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();
    component.drawing.set(true);
    const element = {
      getBoundingClientRect: () => ({ left: 10, top: 20, width: 200, height: 100 }),
      setPointerCapture: () => undefined,
    } as unknown as HTMLElement;
    const event = (x: number, y: number) => ({
      currentTarget: element, clientX: x, clientY: y,
      pointerId: 1, preventDefault: () => undefined,
    }) as unknown as PointerEvent;
    component.pointerDown(event(170, 100));
    component.pointerMove(event(50, 40));
    component.pointerUp(event(50, 40));
    expect(component.draft()?.x).toBeCloseTo(0.2);
    expect(component.draft()?.y).toBeCloseTo(0.2);
    expect(component.draft()?.width).toBeCloseTo(0.6);
    expect(component.draft()?.height).toBeCloseTo(0.6);
  });

  it('does not load facial curation for video media', async () => {
    const media = {
      id: 'video-1',
      original_name: 'video.mp4',
      media_type: 'video' as const,
      original_date: null,
    };
    const createUrl = vi.spyOn(URL, 'createObjectURL').mockReturnValue('blob:poster');

    const selecting = component.selectMedia(media);
    const request = http.expectOne('/api/fotos/media/video-1/poster');
    expect(request.request.method).toBe('GET');
    request.flush(new Blob(['poster'], { type: 'image/webp' }));

    const descriptionRequest = http.expectOne('/api/fotos/media/video-1');
    expect(descriptionRequest.request.method).toBe('GET');
    descriptionRequest.flush({ ...media, description: 'Vídeo de teste' });

    let previewRequest;
    for (let attempt = 0; attempt < 20; attempt++) {
      const requests = http.match('/api/fotos/media/video-1/preview');
      if (requests.length) {
        previewRequest = requests[0];
        break;
      }
      await Promise.resolve();
    }
    if (!previewRequest) {
      throw new Error('Requisição de pré-visualização do vídeo não foi iniciada.');
    }
    expect(previewRequest.request.method).toBe('GET');
    previewRequest.flush(new Blob(['video'], { type: 'video/mp4' }));

    await selecting;

    expect(component.faces()).toEqual([]);
    expect(component.faceTotal()).toBe(0);
    expect(component.imageUrl()).toBe('blob:poster');
    expect(component.mediaDescription()).toBe('Vídeo de teste');
    http.expectNone('/api/fotos/curation/media/video-1/faces');
    createUrl.mockRestore();
  });

  it('saves photo rotation and reloads its preview', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();

    const media = {
      id: 'media-1',
      original_name: 'foto.jpg',
      media_type: 'image' as const,
      original_date: null,
    };

    component.selectedMedia.set(media);
    component.rotationDegrees.set(90);
    component.savedRotationDegrees.set(0);

    const createUrl = vi.spyOn(URL, 'createObjectURL').mockReturnValue('blob:rotated');

    try {
      const saving = component.saveRotation();

      const request = http.expectOne('/api/fotos/media/media-1/rotation');
      expect(request.request.method).toBe('PATCH');
      expect(request.request.body).toEqual({ rotation_degrees: 90 });
      request.flush({ rotation_degrees: 90 });

      await Promise.resolve();

      http.expectOne('/api/fotos/media/media-1/preview')
        .flush(new Blob(['image'], { type: 'image/webp' }));

      http.expectOne(request =>
        request.url === '/api/fotos/curation/media/media-1/faces',
      ).flush({ items: [], page: 1, total: 0, total_pages: 0 });

      http.expectOne('/api/fotos/media/media-1')
        .flush({ rotation_degrees: 90 });

      await saving;

      expect(component.savedRotationDegrees()).toBe(90);
      expect(component.rotationDegrees()).toBe(90);
      expect(component.rotationChanged()).toBe(false);

      http.expectOne('/api/fotos/curation/summary')
        .flush({ pending: 0, unknown: 0 });
    } finally {
      createUrl.mockRestore();
    }
  });
  it('refreshes an existing unidentified face after analysing again', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();
    const media = { id: 'media-1', original_name: 'maximo.jpg',
      media_type: 'image' as const, original_date: null };
    const unknown = { id: 'face-1', x: 0.1, y: 0.1, width: 0.4, height: 0.4,
      origin: 'detected' as const, status: 'unknown' as const,
      person_id: null, confidence: null };
    component.selectedMedia.set(media);
    component.faces.set([unknown]);
    component.faceTotal.set(1);
    const createUrl = vi.spyOn(URL, 'createObjectURL').mockReturnValue('blob:preview');

    const analysing = component.detect();
    http.expectOne('/api/fotos/curation/media/media-1/detect').flush([
      { ...unknown, status: 'suggested', person_id: 'person-1', confidence: 0.82 },
    ]);
    await Promise.resolve();
    http.expectOne('/api/fotos/media/media-1/preview').flush(
      new Blob(['image'], { type: 'image/webp' }),
    );
    http.expectOne(request => request.url === '/api/fotos/curation/media/media-1/faces')
      .flush({ items: [{ ...unknown, status: 'suggested', person_id: 'person-1',
        confidence: 0.82 }], page: 1, total: 1, total_pages: 1 });
    http.expectOne('/api/fotos/media/media-1')
      .flush({ rotation_degrees: 0 });
    await analysing;
    expect(component.faces()).toHaveLength(1);
    expect(component.faces()[0].status).toBe('suggested');
    expect(component.faceTotal()).toBe(1);
    expect(component.message()).toContain('atualizado');
    http.expectOne('/api/fotos/curation/summary').flush({ pending: 1, unknown: 0 });
    createUrl.mockRestore();
  });
  it('confirms suggested faces before completing curation', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();

    component.selectedMedia.set({
      id: 'photo-test',
      original_name: 'foto.jpg',
      media_type: 'image',
      original_date: null,
    });

    const completing = component.setCurationCompleted(true);

    const facesRequest = http.expectOne(
      '/api/fotos/curation/media/photo-test/faces?page=1&page_size=50',
    );

    facesRequest.flush({
      items: [{
        id: 'face-test',
        status: 'suggested',
        person_id: 'person-test',
      }],
      page: 1,
      total: 1,
      total_pages: 1,
    });

    await Promise.resolve();

    const confirmation = http.expectOne(
      '/api/fotos/curation/faces/face-test/confirm',
    );

    expect(confirmation.request.method).toBe('POST');
    expect(confirmation.request.body).toEqual({
      person_id: 'person-test',
    });

    expect(http.match(
      request => request.url.includes('/completion'),
    )).toHaveLength(0);

    confirmation.flush({
      id: 'face-test',
      status: 'confirmed',
      person_id: 'person-test',
    });

    await Promise.resolve();

    const completion = http.expectOne(
      request => request.url ===
        '/api/fotos/curation/media/photo-test/completion',
    );

    expect(completion.request.method).toBe('POST');
    expect(completion.request.params.get('completed')).toBe('true');

    completion.flush({ curation_completed: true });

    await Promise.resolve();

    http.expectOne(request =>
      request.url === '/api/fotos/curation/media',
    ).flush({
      items: [],
      page: 1,
      total: 0,
      total_pages: 0,
    });

    await completing;

    http.expectOne('/api/fotos/curation/summary')
      .flush({ pending: 0, unknown: 0 });
  });

  it('moves a photograph to the selected album before completing curation', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();

    component.selectedMedia.set({
      id: 'photo-album',
      original_name: 'familia.jpg',
      media_type: 'image',
      original_date: null,
    });

    component.originalAlbumId.set('album-old');
    component.destinationAlbumId.set('album-new');

    const completing = component.setCurationCompleted(true);

    http.expectOne(
      '/api/fotos/curation/media/photo-album/faces?page=1&page_size=50',
    ).flush({
      items: [],
      page: 1,
      total: 0,
      total_pages: 0,
    });

    await Promise.resolve();

    const transfer = http.expectOne('/api/fotos/media/bulk');

    expect(transfer.request.method).toBe('PATCH');
    expect(transfer.request.body).toEqual({
      operation: 'set_album',
      media_ids: ['photo-album'],
      album_id: 'album-new',
    });

    expect(http.match(request =>
      request.url.includes('/completion'),
    )).toHaveLength(0);

    transfer.flush({
      operation: 'set_album',
      requested_count: 1,
      succeeded_count: 1,
      failed_count: 0,
      results: [],
    });

    await Promise.resolve();

    expect(component.originalAlbumId()).toBe('album-new');

    const completion = http.expectOne(
      request => request.url ===
        '/api/fotos/curation/media/photo-album/completion',
    );

    expect(completion.request.method).toBe('POST');
    expect(completion.request.params.get('completed')).toBe('true');

    completion.flush({ curation_completed: true });

    await Promise.resolve();

    http.expectOne(request =>
      request.url === '/api/fotos/curation/media',
    ).flush({
      items: [],
      page: 1,
      total: 0,
      total_pages: 0,
    });

    await completing;

    http.expectOne('/api/fotos/curation/summary')
      .flush({ pending: 0, unknown: 0 });
  });
  it('keeps the current album without an unnecessary transfer', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();

    component.selectedMedia.set({
      id: 'photo-same-album',
      original_name: 'familia.jpg',
      media_type: 'image',
      original_date: null,
    });

    component.originalAlbumId.set('album-family');
    component.destinationAlbumId.set('album-family');

    const completing = component.setCurationCompleted(true);

    http.expectOne(
      '/api/fotos/curation/media/photo-same-album/faces?page=1&page_size=50',
    ).flush({
      items: [],
      page: 1,
      total: 0,
      total_pages: 0,
    });

    await Promise.resolve();

    expect(http.match('/api/fotos/media/bulk')).toHaveLength(0);

    const completion = http.expectOne(
      request => request.url ===
        '/api/fotos/curation/media/photo-same-album/completion',
    );

    expect(completion.request.method).toBe('POST');
    expect(completion.request.params.get('completed')).toBe('true');

    completion.flush({ curation_completed: true });

    await Promise.resolve();

    http.expectOne(request =>
      request.url === '/api/fotos/curation/media',
    ).flush({
      items: [],
      page: 1,
      total: 0,
      total_pages: 0,
    });

    await completing;

    http.expectOne('/api/fotos/curation/summary')
      .flush({ pending: 0, unknown: 0 });

    expect(http.match('/api/fotos/media/bulk')).toHaveLength(0);
    expect(component.error()).toBeNull();
    expect(component.busy()).toBe(false);
  });
  it('does not complete curation when album transfer fails', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();

    component.selectedMedia.set({
      id: 'photo-transfer-failure',
      original_name: 'familia.jpg',
      media_type: 'image',
      original_date: null,
    });

    component.originalAlbumId.set('album-old');
    component.destinationAlbumId.set('album-new');

    const completing = component.setCurationCompleted(true);

    http.expectOne(
      '/api/fotos/curation/media/photo-transfer-failure/faces?page=1&page_size=50',
    ).flush({
      items: [],
      page: 1,
      total: 0,
      total_pages: 0,
    });

    await Promise.resolve();

    const transfer = http.expectOne('/api/fotos/media/bulk');

    expect(transfer.request.method).toBe('PATCH');

    transfer.flush({
      operation: 'set_album',
      requested_count: 1,
      succeeded_count: 0,
      failed_count: 1,
      results: [],
    });

    await completing;

    expect(http.match(request =>
      request.url.includes('/completion'),
    )).toHaveLength(0);

    expect(component.originalAlbumId()).toBe('album-old');
    expect(component.destinationAlbumId()).toBe('album-new');
    expect(component.error()).toContain(
      'Não foi possível atualizar o álbum de destino.',
    );
    expect(component.busy()).toBe(false);
  });
  it('does not complete curation when a face confirmation fails', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();

    component.selectedMedia.set({
      id: 'photo-failure',
      original_name: 'foto.jpg',
      media_type: 'image',
      original_date: null,
    });

    const completing = component.setCurationCompleted(true);

    http.expectOne(
      '/api/fotos/curation/media/photo-failure/faces?page=1&page_size=50',
    ).flush({
      items: [{
        id: 'face-failure',
        status: 'suggested',
        person_id: 'person-1',
      }],
      page: 1,
      total: 1,
      total_pages: 1,
    });

    await Promise.resolve();

    http.expectOne(
      '/api/fotos/curation/faces/face-failure/confirm',
    ).flush(
      { detail: 'Falha na confirmação do rosto.' },
      { status: 500, statusText: 'Internal Server Error' },
    );

    await completing;

    expect(http.match(request =>
      request.url.includes('/completion'),
    )).toHaveLength(0);

    expect(component.error()).toBeTruthy();
    expect(component.busy()).toBe(false);
  });

  it('does not delete a photograph when confirmation is cancelled', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();

    component.selectedMedia.set({
      id: 'photo-delete',
      original_name: 'familia.jpg',
      media_type: 'image',
      original_date: null,
    });

    const confirmSpy = vi.spyOn(window, 'confirm').mockReturnValue(false);

    try {
      await component.deleteSelectedMedia();

      expect(confirmSpy).toHaveBeenCalledOnce();
      expect(http.match(request =>
        request.method === 'DELETE',
      )).toHaveLength(0);

      expect(component.busy()).toBe(false);
    } finally {
      confirmSpy.mockRestore();
    }
  });

  it('deletes a photograph after confirmation and refreshes curation', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();

    component.selectedMedia.set({
      id: 'photo-approved',
      original_name: 'familia.jpg',
      media_type: 'image',
      original_date: null,
    });

    component.media.set([component.selectedMedia()!]);
    component.mediaPage.set(1);

    const confirmSpy = vi.spyOn(window, 'confirm').mockReturnValue(true);

    try {
      const deleting = component.deleteSelectedMedia();

      const deleteRequest = http.expectOne(
        '/api/fotos/media/photo-approved',
      );

      expect(deleteRequest.request.method).toBe('DELETE');
      expect(confirmSpy).toHaveBeenCalledOnce();

      deleteRequest.flush(null, {
        status: 204,
        statusText: 'No Content',
      });

      await Promise.resolve();

      http.expectOne(request =>
        request.url === '/api/fotos/curation/media',
      ).flush({
        items: [],
        page: 1,
        total: 0,
        total_pages: 0,
      });

      await deleting;

      expect(component.selectedMedia()).toBeNull();
      expect(component.media()).toHaveLength(0);
      expect(component.message()).toContain('excluída');
      expect(component.busy()).toBe(false);

      http.expectOne('/api/fotos/curation/summary')
        .flush({ pending: 0, unknown: 0 });
    } finally {
      confirmSpy.mockRestore();
    }
  });

  it('does not remove facial markings when confirmation is cancelled', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();

    component.selectedMedia.set({
      id: 'photo-faces',
      original_name: 'grupo.jpg',
      media_type: 'image',
      original_date: null,
    });

    component.faceTotal.set(2);

    const confirmSpy = vi.spyOn(window, 'confirm').mockReturnValue(false);

    try {
      await component.removeAllFaces();

      expect(confirmSpy).toHaveBeenCalledOnce();
      expect(http.match(request =>
        request.url.includes('/faces'),
      )).toHaveLength(0);

      expect(component.faceTotal()).toBe(2);
      expect(component.busy()).toBe(false);
    } finally {
      confirmSpy.mockRestore();
    }
  });

  it('removes all facial markings after confirmation', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();

    component.selectedMedia.set({
      id: 'photo-group',
      original_name: 'grupo.jpg',
      media_type: 'image',
      original_date: null,
    });
    component.faceTotal.set(2);

    const confirmSpy = vi.spyOn(window, 'confirm').mockReturnValue(true);

    try {
      const removing = component.removeAllFaces();

      http.expectOne(
        '/api/fotos/curation/media/photo-group/faces?page=1&page_size=50',
      ).flush({
        items: [
          { id: 'face-a' },
          { id: 'face-b' },
        ],
        page: 1,
        total: 2,
        total_pages: 1,
      });

      await Promise.resolve();

      const firstDelete = http.expectOne(
        '/api/fotos/curation/faces/face-a',
      );
      expect(firstDelete.request.method).toBe('DELETE');
      firstDelete.flush(null, { status: 204, statusText: 'No Content' });

      await Promise.resolve();

      const secondDelete = http.expectOne(
        '/api/fotos/curation/faces/face-b',
      );
      expect(secondDelete.request.method).toBe('DELETE');
      secondDelete.flush(null, { status: 204, statusText: 'No Content' });

      await removing;

      expect(component.faces()).toHaveLength(0);
      expect(component.faceTotal()).toBe(0);
      expect(component.selectedFaceId()).toBeNull();
      expect(component.message()).toContain('removidas');

      http.expectOne('/api/fotos/curation/summary')
        .flush({ pending: 0, unknown: 0 });
    } finally {
      confirmSpy.mockRestore();
    }
  });

  it('reports partial failure when removing facial markings', async () => {
    fixture.componentRef.setInput('canManage', true);
    fixture.detectChanges();

    component.selectedMedia.set({
      id: 'photo-partial',
      original_name: 'grupo.jpg',
      media_type: 'image',
      original_date: null,
    });

    const faces = [
      { id: 'face-a', x: 0.1, y: 0.1, width: 0.2, height: 0.2,
        origin: 'detected' as const, status: 'unknown' as const,
        person_id: null, confidence: null },
      { id: 'face-b', x: 0.4, y: 0.4, width: 0.2, height: 0.2,
        origin: 'detected' as const, status: 'unknown' as const,
        person_id: null, confidence: null },
    ];

    component.faces.set(faces);
    component.faceTotal.set(2);

    const confirmSpy = vi.spyOn(window, 'confirm').mockReturnValue(true);

    try {
      const removing = component.removeAllFaces();

      http.expectOne(
        '/api/fotos/curation/media/photo-partial/faces?page=1&page_size=50',
      ).flush({
        items: faces,
        page: 1,
        total: 2,
        total_pages: 1,
      });

      await Promise.resolve();

      http.expectOne('/api/fotos/curation/faces/face-a')
        .flush(null, { status: 204, statusText: 'No Content' });

      await Promise.resolve();

      http.expectOne('/api/fotos/curation/faces/face-b')
        .flush(
          { detail: 'Falha ao excluir marcação.' },
          { status: 500, statusText: 'Internal Server Error' },
        );

      await removing;

      expect(component.message()).toBeNull();
      expect(component.error()).toBeTruthy();
      expect(component.busy()).toBe(false);

      // A primeira marcação foi excluída com sucesso.
      // A segunda deve permanecer disponível na interface.
      expect(component.faces().map(face => face.id)).toEqual(['face-b']);
      expect(component.faceTotal()).toBe(1);

      http.expectOne('/api/fotos/curation/summary')
        .flush({ pending: 0, unknown: 1 });
    } finally {
      confirmSpy.mockRestore();
    }
  });

});

