import { useState } from 'react';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Label } from '@/components/ui/label';
import { useToast } from '@/hooks/use-toast';
import { Loader2, Upload, Download, Unlock } from 'lucide-react';
import ImagePreview from './ImagePreview';
import ParameterForm from './ParameterForm';

export default function DecryptionPanel() {
  const [encryptedImage, setEncryptedImage] = useState<File | null>(null);
  const [encryptedPreview, setEncryptedPreview] = useState<string>('');
  const [decryptedPreview, setDecryptedPreview] = useState<string>('');
  const [decryptedFilename, setDecryptedFilename] = useState<string>('');
  const [isDecrypting, setIsDecrypting] = useState(false);
  const [parameters, setParameters] = useState({
    seed: '0.5',
    r: '3.9',
    key: ''
  });
  const { toast } = useToast();

  const handleImageUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      if (!file.type.startsWith('image/')) {
        toast({
          title: 'Invalid file type',
          description: 'Please upload an image file (PNG, JPG, JPEG)',
          variant: 'destructive'
        });
        return;
      }

      setEncryptedImage(file);
      const reader = new FileReader();
      reader.onloadend = () => {
        setEncryptedPreview(reader.result as string);
      };
      reader.readAsDataURL(file);
      setDecryptedPreview('');
      setDecryptedFilename('');
    }
  };

  const handleDecrypt = async () => {
    if (!encryptedImage) {
      toast({
        title: 'No image selected',
        description: 'Please upload an encrypted image first',
        variant: 'destructive'
      });
      return;
    }

    if (!parameters.key || parameters.key.length < 4) {
      toast({
        title: 'Invalid key',
        description: 'Decryption key must be at least 4 characters',
        variant: 'destructive'
      });
      return;
    }

    setIsDecrypting(true);

    try {
      const formData = new FormData();
      formData.append('image', encryptedImage);
      formData.append('seed', parameters.seed);
      formData.append('r', parameters.r);
      formData.append('key', parameters.key);

      const response = await fetch('http://localhost:5000/api/decrypt', {
        method: 'POST',
        body: formData
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || 'Decryption failed');
      }

      setDecryptedFilename(data.decrypted_filename);
      setDecryptedPreview(`http://localhost:5000/api/preview/decrypted/${data.decrypted_filename}`);

      toast({
        title: 'Decryption successful',
        description: 'Your image has been decrypted successfully',
      });
    } catch (error) {
      toast({
        title: 'Decryption failed',
        description: error instanceof Error ? error.message : 'An error occurred. Make sure you use the correct parameters.',
        variant: 'destructive'
      });
    } finally {
      setIsDecrypting(false);
    }
  };

  const handleDownload = () => {
    if (decryptedFilename) {
      window.open(`http://localhost:5000/api/download/decrypted/${decryptedFilename}`, '_blank');
    }
  };

  return (
    <div className="max-w-6xl mx-auto">
      <Card className="bg-slate-800/50 border-slate-700">
        <CardHeader>
          <CardTitle className="text-white flex items-center gap-2">
            <Unlock className="w-5 h-5 text-emerald-400" />
            Decrypt Medical Image
          </CardTitle>
          <CardDescription className="text-slate-400">
            Upload an encrypted image and provide the correct parameters to recover the original
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-6">
          {/* Upload Section */}
          <div className="space-y-2">
            <Label htmlFor="upload-decrypt" className="text-white">Upload Encrypted Image</Label>
            <div className="border-2 border-dashed border-slate-600 rounded-lg p-8 text-center hover:border-emerald-500 transition-colors cursor-pointer bg-slate-900/50">
              <input
                id="upload-decrypt"
                type="file"
                accept="image/*"
                onChange={handleImageUpload}
                className="hidden"
              />
              <label htmlFor="upload-decrypt" className="cursor-pointer">
                <Upload className="w-12 h-12 text-slate-400 mx-auto mb-4" />
                <p className="text-white mb-2">Click to upload encrypted image</p>
                <p className="text-sm text-slate-400">PNG, JPG, JPEG (Max 16MB)</p>
              </label>
            </div>
          </div>

          {/* Parameters */}
          <div className="bg-amber-500/10 border border-amber-500/20 rounded-lg p-4">
            <p className="text-amber-400 text-sm flex items-center gap-2">
              <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
              </svg>
              Use the exact same parameters that were used for encryption
            </p>
          </div>

          <ParameterForm parameters={parameters} setParameters={setParameters} />

          {/* Decrypt Button */}
          <Button
            onClick={handleDecrypt}
            disabled={!encryptedImage || isDecrypting}
            className="w-full bg-emerald-500 hover:bg-emerald-600 text-white"
            size="lg"
          >
            {isDecrypting ? (
              <>
                <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                Decrypting...
              </>
            ) : (
              <>
                <Unlock className="mr-2 h-4 w-4" />
                Decrypt Image
              </>
            )}
          </Button>

          {/* Image Previews */}
          {(encryptedPreview || decryptedPreview) && (
            <div className="grid md:grid-cols-2 gap-6 mt-6">
              {encryptedPreview && (
                <ImagePreview
                  src={encryptedPreview}
                  title="Encrypted Image"
                  file={encryptedImage}
                />
              )}
              {decryptedPreview && (
                <ImagePreview
                  src={decryptedPreview}
                  title="Decrypted Image"
                  onDownload={handleDownload}
                />
              )}
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}