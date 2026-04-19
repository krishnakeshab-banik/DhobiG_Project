'use client'

import React, { useEffect, useMemo, useRef, useState } from 'react'
import { Camera, ImagePlus, Sparkles } from 'lucide-react'
import { detectCloth, saveCloth, type Cloth } from '@/lib/api'

export default function OnboardingPage() {
  const [clothImageFile, setClothImageFile] = useState<File | null>(null)
  const [barcodeImageFile, setBarcodeImageFile] = useState<File | null>(null)
  const [brandTagFile, setBrandTagFile] = useState<File | null>(null)
  const [washingTagFile, setWashingTagFile] = useState<File | null>(null)
  const [clothPreview, setClothPreview] = useState<string | null>(null)
  const [barcodePreview, setBarcodePreview] = useState<string | null>(null)
  const [brandTagPreview, setBrandTagPreview] = useState<string | null>(null)
  const [washingTagPreview, setWashingTagPreview] = useState<string | null>(null)
  const [detectedCloth, setDetectedCloth] = useState<Cloth | null>(null)
  const [isSaving, setIsSaving] = useState(false)
  const [saveMessage, setSaveMessage] = useState<string | null>(null)
  const [captureMode, setCaptureMode] = useState<'camera' | 'upload'>('camera')
  const [uploadedPhotoName, setUploadedPhotoName] = useState<string | null>(null)
  const [isDetecting, setIsDetecting] = useState(false)
  const videoRef = useRef<HTMLVideoElement | null>(null)
  const streamRef = useRef<MediaStream | null>(null)

  const detectedSummary = useMemo(() => {
    if (!detectedCloth) {
      return 'Capture a cloth photo to see AI details here.'
    }

    return `AI detected: ${detectedCloth.name}`
  }, [detectedCloth])

  const revokeUrl = (url: string | null) => {
    if (url) URL.revokeObjectURL(url)
  }

  useEffect(() => {
    return () => {
      revokeUrl(clothPreview)
      revokeUrl(barcodePreview)
      revokeUrl(brandTagPreview)
      revokeUrl(washingTagPreview)
    }
  }, [clothPreview, barcodePreview, brandTagPreview, washingTagPreview])

  const handleClothUpload = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0]
    if (!file) return

    revokeUrl(clothPreview)
    setClothImageFile(file)
    setClothPreview(URL.createObjectURL(file))
    setUploadedPhotoName(file.name)
    setSaveMessage(null)
  }

  const handleBarcodeUpload = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0]
    if (!file) return

    revokeUrl(barcodePreview)
    setBarcodeImageFile(file)
    setBarcodePreview(URL.createObjectURL(file))
  }

  const handleBrandTagUpload = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0]
    if (!file) return

    revokeUrl(brandTagPreview)
    setBrandTagFile(file)
    setBrandTagPreview(URL.createObjectURL(file))
  }

  const handleWashingTagUpload = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0]
    if (!file) return

    revokeUrl(washingTagPreview)
    setWashingTagFile(file)
    setWashingTagPreview(URL.createObjectURL(file))
  }

  const handleDetect = async () => {
    if (!clothImageFile) {
      setSaveMessage('Please provide a cloth image to detect.')
      return
    }

    setIsDetecting(true)
    setSaveMessage(null)

    const formData = new FormData()
    formData.append('cloth_image', clothImageFile)
    if (barcodeImageFile) formData.append('barcode_image', barcodeImageFile)
    if (brandTagFile) formData.append('brand_tag', brandTagFile)
    if (washingTagFile) formData.append('washing_instruction', washingTagFile)

    try {
      const response = await detectCloth(formData)
      setDetectedCloth(response.data)
      if (!response.data.image && clothPreview) {
        setDetectedCloth((prev) => (prev ? { ...prev, image: clothPreview } : prev))
      }
    } catch (error) {
      console.error('Detect failed', error)
      setSaveMessage('Unable to detect item from the selected photos.')
    } finally {
      setIsDetecting(false)
    }
  }

  const handleSaveCloth = async () => {
    if (!detectedCloth) return
    setIsSaving(true)
    setSaveMessage(null)

    try {
      const response = await saveCloth({
        name: detectedCloth.name,
        category: detectedCloth.category,
        color: detectedCloth.color,
        fabric: detectedCloth.fabric,
        care: detectedCloth.care,
        location: detectedCloth.location ?? 'Unassigned',
        image: detectedCloth.image,
        barcode_id: detectedCloth.barcode_id,
        optional_images: detectedCloth.optional_images,
        metadata: detectedCloth.metadata,
      })
      setDetectedCloth(response.data)
      setSaveMessage('Saved to wardrobe successfully.')
    } catch (error) {
      console.error('Save failed', error)
      setSaveMessage('Unable to save item at the moment.')
    } finally {
      setIsSaving(false)
    }
  }

  const capturePhoto = async () => {
    if (!videoRef.current) return

    const canvas = document.createElement('canvas')
    canvas.width = videoRef.current.videoWidth
    canvas.height = videoRef.current.videoHeight
    const ctx = canvas.getContext('2d')
    if (!ctx) return
    ctx.drawImage(videoRef.current, 0, 0)

    canvas.toBlob(async (blob) => {
      if (!blob) return
      const file = new File([blob], 'capture.jpg', { type: 'image/jpeg' })
      revokeUrl(clothPreview)
      setClothImageFile(file)
      setClothPreview(URL.createObjectURL(file))
      setUploadedPhotoName('Camera Capture')
      setSaveMessage(null)

      const formData = new FormData()
      formData.append('cloth_image', file)
      if (barcodeImageFile) formData.append('barcode_image', barcodeImageFile)
      if (brandTagFile) formData.append('brand_tag', brandTagFile)
      if (washingTagFile) formData.append('washing_instruction', washingTagFile)

      try {
        const response = await detectCloth(formData)
        setDetectedCloth(response.data)
      } catch (error) {
        console.error('Detect failed', error)
        setSaveMessage('Unable to detect cloth from camera.')
      }
    }, 'image/jpeg')
  }

  useEffect(() => {
    const stopStream = () => {
      streamRef.current?.getTracks().forEach((track) => track.stop())
      streamRef.current = null
      if (videoRef.current) {
        videoRef.current.srcObject = null
      }
    }

    if (captureMode !== 'camera') {
      stopStream()
      return undefined
    }

    const startStream = async () => {
      try {
        const stream = await navigator.mediaDevices.getUserMedia({
          video: { facingMode: 'environment' },
          audio: false,
        })
        streamRef.current = stream
        if (videoRef.current) {
          videoRef.current.srcObject = stream
          try {
            await videoRef.current.play()
          } catch (e: any) {
            if (e.name !== 'AbortError') {
              console.error('Camera play failed', e)
            }
          }
        }
      } catch (error) {
        console.error('Camera access failed', error)
      }
    }

    startStream()

    return () => {
      stopStream()
    }
  }, [captureMode])

  return (
    <div className="min-h-screen bg-white">
      <section className="px-8 py-12 max-w-6xl mx-auto grid lg:grid-cols-[1.1fr_0.9fr] gap-12 items-start">
        <div>
          <div className="inline-flex items-center rounded-full border border-[#d7e6f5] text-[#037cb4] px-4 py-1 text-xs font-semibold mb-5">
            AI Cloth Onboarding
          </div>
          <h1 className="text-4xl md:text-5xl font-semibold tracking-tight text-gray-900 mb-5">
            Four-step wardrobe onboarding
          </h1>
          <p className="text-gray-600 text-lg leading-relaxed mb-8 max-w-xl">
            Upload or capture your cloth, barcode, clothing tag, and care tag. DhobiAI will extract details, save everything to your wardrobe, and keep all photos linked to the item.
          </p>

          <div className="rounded-3xl border border-[#e7ebf0] bg-[#f7f9fc] p-6 shadow-sm">
            <div className="relative mb-6 flex w-full max-w-sm items-center rounded-full border border-[#d7e6f5] bg-white p-1 text-sm font-semibold text-gray-500">
              <span
                className={`absolute inset-y-1 left-1 w-1/2 rounded-full bg-[#037cb4] transition-transform ${
                  captureMode === 'camera' ? 'translate-x-0' : 'translate-x-full'
                }`}
              />
              <label className="relative z-10 flex w-1/2 cursor-pointer items-center justify-center gap-2 rounded-full py-2">
                <input
                  type="radio"
                  name="capture-mode"
                  className="sr-only"
                  checked={captureMode === 'camera'}
                  onChange={() => setCaptureMode('camera')}
                />
                <span className={captureMode === 'camera' ? 'text-white' : 'text-gray-500'}>
                  Use Camera
                </span>
              </label>
              <label className="relative z-10 flex w-1/2 cursor-pointer items-center justify-center gap-2 rounded-full py-2">
                <input
                  type="radio"
                  name="capture-mode"
                  className="sr-only"
                  checked={captureMode === 'upload'}
                  onChange={() => setCaptureMode('upload')}
                />
                <span className={captureMode === 'upload' ? 'text-white' : 'text-gray-500'}>
                  Upload Photo
                </span>
              </label>
            </div>

            {captureMode === 'camera' ? (
              <div className="rounded-3xl border border-[#e7ebf0] bg-white p-5">
                <p className="text-sm text-gray-500 mb-4">Live camera capture</p>
                <div className="relative flex aspect-square w-full items-center justify-center overflow-hidden rounded-2xl border border-dashed border-[#cbd7e6] bg-[#f7f9fc]">
                  <video ref={videoRef} playsInline muted className="h-full w-full object-cover" />
                  <div className="pointer-events-none absolute inset-0 flex items-center justify-center">
                    <div className="rounded-2xl border-2 border-white/70 h-40 w-40" />
                  </div>
                  <div className="absolute bottom-4 left-1/2 -translate-x-1/2 rounded-full bg-white/90 px-4 py-2 text-xs font-semibold text-[#037cb4]">
                    Center the cloth in frame
                  </div>
                </div>
                <button
                  onClick={capturePhoto}
                  className="mt-4 inline-flex items-center gap-2 rounded-full bg-[#037cb4] px-6 py-2.5 text-xs font-bold text-white shadow-md hover:bg-[#0269a0]"
                >
                  <Camera size={16} />
                  Capture & Detect
                </button>
              </div>
            ) : (
              <div className="rounded-3xl border border-[#e7ebf0] bg-white p-5">
                <p className="text-sm text-gray-500 mb-4">Upload cloth photo</p>
                <label className="relative flex aspect-square w-full items-center justify-center rounded-2xl border border-dashed border-[#cbd7e6] bg-[#f7f9fc] text-[#037cb4] cursor-pointer">
                  <div className="flex flex-col items-center gap-2 text-sm font-medium">
                    <ImagePlus size={22} />
                    Drop or browse photo
                  </div>
                  <input
                    type="file"
                    accept="image/*"
                    className="absolute inset-0 opacity-0 cursor-pointer"
                    onChange={handleClothUpload}
                  />
                </label>
                {uploadedPhotoName ? (
                  <p className="mt-3 text-xs text-gray-500">Uploaded: {uploadedPhotoName}</p>
                ) : null}
              </div>
            )}

            <div className="mt-6 space-y-4">
              <div className="rounded-3xl border border-[#e7ebf0] bg-white p-5">
                <p className="text-sm font-semibold text-gray-700 mb-3">Barcode / Tag uploads</p>
                <div className="grid gap-4 md:grid-cols-2">
                  <label className="rounded-2xl border border-dashed border-[#cbd7e6] bg-[#f7f9fc] p-4 text-sm text-gray-600 cursor-pointer">
                    <span className="block mb-2 font-semibold text-gray-800">Cloth Barcode</span>
                    <input
                      type="file"
                      accept="image/*"
                      className="w-full text-sm text-gray-500"
                      onChange={handleBarcodeUpload}
                    />
                    {barcodePreview ? (
                      <img src={barcodePreview} alt="Barcode preview" className="mt-3 h-24 w-full rounded-2xl object-cover" />
                    ) : barcodeImageFile ? (
                      <p className="mt-2 text-xs text-gray-500">Uploaded barcode image</p>
                    ) : null}
                  </label>
                  <label className="rounded-2xl border border-dashed border-[#cbd7e6] bg-[#f7f9fc] p-4 text-sm text-gray-600 cursor-pointer">
                    <span className="block mb-2 font-semibold text-gray-800">Clothing Tag</span>
                    <input
                      type="file"
                      accept="image/*"
                      className="w-full text-sm text-gray-500"
                      onChange={handleBrandTagUpload}
                    />
                    {brandTagPreview ? (
                      <img src={brandTagPreview} alt="Brand tag preview" className="mt-3 h-24 w-full rounded-2xl object-cover" />
                    ) : brandTagFile ? (
                      <p className="mt-2 text-xs text-gray-500">Uploaded clothing tag</p>
                    ) : null}
                  </label>
                  <label className="md:col-span-2 rounded-2xl border border-dashed border-[#cbd7e6] bg-[#f7f9fc] p-4 text-sm text-gray-600 cursor-pointer">
                    <span className="block mb-2 font-semibold text-gray-800">Washing / Care Tag</span>
                    <input
                      type="file"
                      accept="image/*"
                      className="w-full text-sm text-gray-500"
                      onChange={handleWashingTagUpload}
                    />
                    {washingTagPreview ? (
                      <img src={washingTagPreview} alt="Washing tag preview" className="mt-3 h-24 w-full rounded-2xl object-cover" />
                    ) : washingTagFile ? (
                      <p className="mt-2 text-xs text-gray-500">Uploaded washing tag</p>
                    ) : null}
                  </label>
                </div>
              </div>
              <button
                onClick={handleDetect}
                disabled={isDetecting}
                className="w-full rounded-full bg-[#037cb4] px-6 py-3 text-sm font-semibold text-white hover:bg-[#0269a0] transition disabled:opacity-60"
              >
                {isDetecting ? 'Detecting…' : 'Detect from all photos'}
              </button>
            </div>
          </div>
        </div>

        <aside className="rounded-[32px] border border-[#e7ebf0] bg-white p-6 shadow-sm sticky top-8">
          <p className="text-xs font-semibold tracking-[0.3em] text-gray-400">AI DETECTION</p>
          <div className="mt-4 rounded-3xl border border-[#edf1f6] bg-[#f7f9fc] p-5">
            {detectedCloth ? (
              <div className="space-y-4">
                <div
                  className="h-52 rounded-2xl"
                  style={{
                    backgroundImage: `url(${detectedCloth.image})`,
                    backgroundSize: 'cover',
                    backgroundPosition: 'center',
                  }}
                />
                <div>
                  <h3 className="text-xl font-semibold text-gray-900">{detectedCloth.name}</h3>
                  <p className="text-sm text-gray-500">ID {detectedCloth.id}</p>
                </div>
                <div className="grid grid-cols-2 gap-3 text-sm text-gray-600">
                  <span>Category: {detectedCloth.category}</span>
                  <span>Color: {detectedCloth.color}</span>
                  <span>Fabric: {detectedCloth.fabric}</span>
                  <span>Care: {detectedCloth.care}</span>
                </div>
                <div className="flex flex-col gap-3">
                  <button
                    onClick={handleSaveCloth}
                    disabled={isSaving}
                    className="w-full rounded-full bg-[#037cb4] px-4 py-3 text-sm font-semibold text-white hover:bg-[#0269a0] transition disabled:cursor-not-allowed disabled:opacity-60"
                  >
                    {isSaving ? 'Saving…' : 'Save to wardrobe'}
                  </button>
                  {saveMessage ? <p className="text-sm text-gray-600">{saveMessage}</p> : null}
                </div>
                <div className="rounded-2xl border border-[#d7e6f5] bg-white p-4">
                  <p className="text-xs uppercase tracking-[0.2em] text-gray-400 mb-3">Onboarding Images</p>
                  <div className="grid grid-cols-2 gap-3">
                    <img src={detectedCloth.image} alt="Cloth" className="h-24 w-full rounded-2xl object-cover" />
                    {detectedCloth.optional_images?.map((src, idx) => (
                      <img key={idx} src={src} alt={`Optional ${idx + 1}`} className="h-24 w-full rounded-2xl object-cover" />
                    ))}
                  </div>
                </div>
                {detectedCloth.barcode_id ? (
                  <div className="rounded-2xl border border-[#e7ebf5] bg-[#f0f8ff] p-4 text-sm text-[#0b4f7a]">
                    <p className="font-semibold">Detected barcode</p>
                    <p>{detectedCloth.barcode_id}</p>
                  </div>
                ) : null}
                {detectedCloth.metadata ? (
                  <div className="rounded-2xl border border-[#edf2ff] bg-[#f8fafc] p-4 text-sm text-gray-700">
                    <p className="text-xs uppercase tracking-[0.2em] text-gray-400 mb-3">Extracted features</p>
                    <div className="grid gap-2 text-sm">
                      {Object.entries(detectedCloth.metadata).map(([key, value]) => (
                        <div key={key} className="flex justify-between gap-3">
                          <span className="font-medium text-gray-600">{key.replace(/_/g, ' ').replace(/\b\w/g, (c) => c.toUpperCase())}</span>
                          <span className="text-right text-gray-500 break-words">{typeof value === 'object' ? JSON.stringify(value) : String(value)}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                ) : null}
                <div className="inline-flex items-center gap-2 rounded-full border border-[#d7e6f5] bg-white px-3 py-2 text-xs font-semibold text-[#037cb4]">
                  <Sparkles size={14} /> Auto-tagged by Dhobi AI
                </div>
              </div>
            ) : (
              <div className="text-sm text-gray-500">
                No cloth detected yet. Upload or capture a photo to populate details.
              </div>
            )}
          </div>
        </aside>
      </section>
    </div>
  )
}
